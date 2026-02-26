import binascii
import json
import os
from Crypto.Cipher import AES, PKCS1_v1_5
from Crypto import Random
import base64

import logging
from Crypto.PublicKey import RSA

logger = logging.getLogger(__name__)

TENANT = os.getenv("TENANT", "dib")


class RSASecure:
    def __init__(self):
        try:            
            with open(f"client_metadata/{TENANT}/keys/rsa_private.pem", "rb") as rsa_key:
                self.rsa_cipher = PKCS1_v1_5.new(RSA.importKey(rsa_key.read()))
            with open(f"client_metadata/{TENANT}/keys/rsa_public.pem", "rb") as rsa_pubkey:
                self.encryptor = PKCS1_v1_5.new(RSA.importKey(rsa_pubkey.read()))
        except FileNotFoundError:
            logger.info("RSA keys not found...")

    def encrypt(self, data):
        return base64.b64encode(self.encryptor.encrypt(data.encode("utf-8"))).decode(
            "utf-8"
        )

    def decrypt(self, data):
        try:
            return self.rsa_cipher.decrypt(base64.b64decode(data), "ERROR").decode(
                "utf-8"
            )
        except ValueError as e:
            logger.info("Issue decrypting/ already decrypted: %s", data)
            return data
            # logger.exception(e)


rsa_cipher = RSASecure()
