from datetime import datetime, timedelta
import os
import json
import logging
from functools import wraps
from typing import Callable
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.serialization import load_pem_private_key
from cryptography.hazmat.primitives.asymmetric.padding import OAEP, MGF1, hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from base64 import b64decode, b64encode

from cache import cache
from sqlalchemy import insert


from ..utils.bb_utility_methods import (
    extract_flow_token,
    get_env_or_default,
    get_env_value,
    get_session_table,
)

from channels_interface.channels.whatsapprcm import Whatsapprcm
from core.routing import create_or_extend_session as ces

PRIVATE_KEY = get_env_or_default("FORMS_PRIVATE_KEY", "")
PASSWORD = get_env_value("FORMS_PRIVATE_KEY_PASSWORD")
LOGLEVEL = get_env_or_default("LOGLEVEL", "INFO")
TENANT = get_env_or_default("TENANT", "")
logger = logging.getLogger(__name__)
logger.setLevel(LOGLEVEL)


class FormCallbackException(Exception):

    def __init__(self, message="", response_data={}, status_code=500):
        self.response_data = response_data
        self.status_code = status_code
        super().__init__(message)

    def serialize(self):
        return JsonResponse(self.response_data, self.status_code)


def decrypt_request(encrypted_flow_data_b64, encrypted_aes_key_b64, initial_vector_b64):
    flow_data = b64decode(encrypted_flow_data_b64)
    iv = b64decode(initial_vector_b64)

    # Decrypt the AES encryption key
    encrypted_aes_key = b64decode(encrypted_aes_key_b64)
    private_key = load_pem_private_key(
        PRIVATE_KEY.encode("utf-8"), password=PASSWORD.encode("utf-8")
    )
    aes_key = private_key.decrypt(
        encrypted_aes_key,
        OAEP(
            mgf=MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None
        ),
    )

    # Decrypt the Flow data
    encrypted_flow_data_body = flow_data[:-16]
    encrypted_flow_data_tag = flow_data[-16:]
    decryptor = Cipher(
        algorithms.AES(aes_key), modes.GCM(iv, encrypted_flow_data_tag)
    ).decryptor()
    decrypted_data_bytes = (
        decryptor.update(encrypted_flow_data_body) + decryptor.finalize()
    )
    decrypted_data = json.loads(decrypted_data_bytes.decode("utf-8"))
    return decrypted_data, aes_key, iv


def encrypt_response(response, aes_key, iv):
    # Flip the initialization vector
    flipped_iv = bytearray()
    for byte in iv:
        flipped_iv.append(byte ^ 0xFF)

    # Encrypt the response data
    encryptor = Cipher(algorithms.AES(aes_key), modes.GCM(flipped_iv)).encryptor()
    return b64encode(
        encryptor.update(json.dumps(response).encode("utf-8"))
        + encryptor.finalize()
        + encryptor.tag
    ).decode("utf-8")


def create_or_extend_session(request):
    flow_token = extract_flow_token(request.decrypted_body.get("flow_token"))
    channel_id, flow_id = flow_token.split("_")
    # request.channel_object = channel = Whatsapprcm(
    #     request.decrypted_body, TENANT, channel_id
    # )
    ces(TENANT,channel_id,"whatsapprcm")


def encryption_wrapper(func: Callable):
    """This is a decorator that wrapps arround your callback
    and hadles the encryption and decryption of the response
    and request respectively

    Args:
        func (Callable): This should be a function that return data(dict)
        incase of success response. else raises exception.

    Returns:
        Callable: A Callable that wraps callback
    """

    @wraps(func)
    def _wrapper(request, *args, **kwargs):
        logger.debug("Raw request body  %s", request.body)
        request_body = json.loads(request.body)
        logger.debug("Request body (before decryption): %s", request_body)

        # Get the encrypted flow_data and encrypted symmetric key and initial vector
        _encrypted_flow_data_b64 = request_body["encrypted_flow_data"]
        _encrypted_aes_key_b64 = request_body["encrypted_aes_key"]
        _initial_vector_b64 = request_body["initial_vector"]

        # Get decrypted data using Stored private key and AES key from payload
        try:
            decrypted_request_body, _aes_key_buffer, _initial_vector_buffer = (
                decrypt_request(
                    _encrypted_flow_data_b64, _encrypted_aes_key_b64, _initial_vector_b64
                )
            )
        except ValueError as e:
            return HttpResponse(status=421)

        
        logger.debug("Request body(after decryption): %s", decrypted_request_body)

        request.decrypted_body = decrypted_request_body

        # Try calling the callback
        try:
            logger.debug("Calling callback....")
            # Get response from func (Callback function)
            _response_body = func(request, *args, **kwargs)

            logger.debug("Response body: %s", _response_body)

        # Incase an error response has to be thrown
        except FormCallbackException as _error:
            # encrypted_response = encrypt_response(
            #     _error_response_body, _aes_key_buffer, _initial_vector_buffer
            # )
            logger.debug("Exception occured in callback %s", str(_error))
            return _error.serialize()

        # Encrypt and send response back
        encrypted_response = encrypt_response(
            _response_body, _aes_key_buffer, _initial_vector_buffer
        )
        print("------------------>", encrypted_response)
        return HttpResponse(encrypted_response, content_type="text/plain")

    return _wrapper


def rec_mask_img(dpa_response):
    if isinstance(dpa_response, dict):
        for k, v in dpa_response.items():
            if isinstance(v, dict) or isinstance(v, list):
                dpa_response[k] = rec_mask_img(v)

            elif (
                isinstance(v, str)
                and len(v) > 40
                and (v.startswith("/9j/") or v.startswith("iVBORw0KGgo="))
            ):
                dpa_response[k] = "<IMAGE DATA MASKED FOR LOGGING>"
        return dpa_response
    elif isinstance(dpa_response, list):
        for i, v in enumerate(dpa_response):
            if isinstance(v, dict) or isinstance(v, list):
                dpa_response[i] = rec_mask_img(v)
            elif (
                isinstance(v, str)
                and len(v) > 40
                and (v.startswith("/9j/") or v.startswith("iVBORw0KGgo="))
            ):
                dpa_response[i] = "<IMAGE DATA MASKED FOR LOGGING>"
        return dpa_response


def log_form_interaction(channel_id, flow_id, request, dpa_response):
    from core.utils.tracker import TrackerStore
    from channels_interface import pubsub_client

    session_id = cache.get(f"session_{TENANT}_whatsapprcm_{channel_id}")
    transaction_id = TrackerStore.get_slot(TENANT,channel_id,"slot_transaction_id")
    intent = TrackerStore.get_slot(TENANT,channel_id,"intent")
    screen = request.get("screen") or request["action"]
    screen_data = request.get("data", {})
    dpa_response = rec_mask_img(dpa_response)
    timestamp = datetime.now()

    data = {
        "channel_id": channel_id,
        "channel_name": "whatsapprcm",
        "session_id": session_id,
        "transaction_id": transaction_id,
        "intent": intent,
        "flow_id": flow_id,
        "method": "whatsapp_flow_data",
        "screen": screen,
        "screen_data": screen_data,
        "dpa_response": dpa_response,
        "timestamp": str(timestamp),
        "tenant": TENANT,
    }

    pubsub_client.produce(
        stream="logging",
        subject=f"logging.{TENANT}.callback.whatsapp_flow_data",
        body=json.dumps(data),  # Convert dict to JSON string
        lazy=False,
    )
    pass
