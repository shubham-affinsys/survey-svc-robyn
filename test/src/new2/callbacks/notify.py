from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
# from core.api.message.dispatcher.utils import Dispatcher
from cache import cache
from django.http import HttpResponse
from rest_framework.exceptions import APIException
from rest_framework.exceptions import ValidationError
from core.utils.process_api import ApiFulfilment
# from core.utils.misc import get_channel_object
from channels_interface.controllers.utils import get_channel_object
from channels_interface.controllers.dispatcher import Dispatcher
import logging,json
import asyncio

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class NotifySerializer(serializers.Serializer):
    tenant = serializers.CharField(max_length=50)
    utter_name = serializers.CharField(max_length=100)
    mobile_number = serializers.CharField(max_length=200)




def callback(request, **kwargs):
    logger.debug(f"params: {request.query_params}")
    logger.debug(f"kwargs: {kwargs}")
    nonce1=request.query_params["nonce1"]    
    nonce1 = nonce1.replace(" ", "+")
    logger.debug(f"nonce1: {nonce1}")
    mobile_number=request.query_params["mobile_number"]    
    mobile_number = mobile_number.replace(" ", "+")
    logger.debug(f"mobile_number: {mobile_number}")
    try:
        mobile_number = decrypt_mobile_number(
            tenant=kwargs["tenant"],
            mobile_number=mobile_number,
            nonce1=nonce1,
        )
    except KeyError:
        raise ValidationError
    serializer = NotifySerializer(
        data=dict(
            tenant=kwargs["tenant"],
            utter_name=request.query_params["utter_name"],
            mobile_number=mobile_number,
        )
    )
    

    serializer.is_valid(raise_exception=True)
    notify_user(**serializer.validated_data)
    return close_page()


def decrypt_mobile_number(tenant, mobile_number, nonce1):
    """
    The decrypt_mobile_number function takes in a tenant, mobile_number and nonce value.
    It then calls the api 'Decrypt mobile number' to decrypt the encrypted mobile number.
    The decrypted mobile number is returned.
    
    :param tenant: Determine which tenant the request is coming from
    :param mobile_number: Pass the encrypted mobile number to the decrypt_mobile_number function
    :param nonce1: Verify the mobile number
    :return: The decrypted mobile number
    
    """
    logger.warning(f"tenant: {tenant}")
    if not mobile_number:
        raise APIException(
            detail="invalid mobile number or nonce value", code="invalid mobile"
        )
    if not all([tenant, mobile_number]):
        raise APIException(
            detail="tenant and mobile_number should be passed into query_params",
            code="missing_params",
        )
    
   
    
    try:
        api_processor = ApiFulfilment(
            {},
            tenant,
            api_name="API_INT_decrypt_mobile_number",
            request=json.dumps({"mobile_number": mobile_number, "nonce1": nonce1}),
            log_api_req_res=False,
        )
        res = api_processor.call_api()
        return res['response'].json().get("mobile_number")
    except Exception as e:
        logger.exception(e)


def notify_user(**kwargs):
    """
    The notify_user function is used to send a message to the user.
    It takes in the following parameters:
        tenant - The name of the tenant for which  number of the this function is being called.
        mobile_number - The mobileuser who needs to be notified.
        utter_name - The name of an utterance template that will be sent as a message.
    
    :param **kwargs: Pass a variable number of keyword arguments to the function
    :return: A dictionary with the following keys:

    """
    key = f"auth_{kwargs['tenant']}_{kwargs['mobile_number']}"
    logger.debug(f"key: {key}")
    if userdata := cache.get(key):
        try:
            dispatcher = Dispatcher(
                get_channel_object(
                    userdata["channel_code"], userdata["channel_id"], kwargs["tenant"]
                )
            )
            ut_name = kwargs['utter_name']
            asyncio.run(dispatcher.utter_template(kwargs['utter_name']))
        except KeyError:
            raise ValidationError("utter_name not found")
    else:
        logger.warning(
            f"userdata not present: {kwargs['tenant']} - {kwargs['mobile_number']}"
        )


def close_page(bbc_cookie=None,bbp_cookie=None,bbetb_cookie=None):
    """
    The close_page function is used to close the current window.
    It can be called with no arguments, or with a token argument.
    If it is called without an argument, then the auth_token cookie will not be set.
    If it is called with a token argument, then that value will be set as the auth_token cookie.
    
    :param token: Set the auth_token cookie
    :return: A response that closes the window
    
    """
    res = HttpResponse("""<html><body><script>window.close()</script></body></html>""")
    if bbc_cookie:
        res.set_cookie("bbc", bbc_cookie)
    elif bbp_cookie:
        res.set_cookie("bbp", bbp_cookie)
    elif bbetb_cookie:
        res.set_cookie("bbetb", bbetb_cookie)
        
    return Response(
                {"message": "Message sent user successfully"},
                status=status.HTTP_200_OK
            )