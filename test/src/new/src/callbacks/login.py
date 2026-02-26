from rest_framework import status
from rest_framework.response import Response
from core.utils.process_api import ApiFulfilment
import logging, json
from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
# from core.api.message.dispatcher.utils import Dispatcher
from cache import cache
from django.http import HttpResponse
from rest_framework.exceptions import APIException
from core.utils.process_api import ApiFulfilment
from core.utils.misc import perform_trigger
# from core.utils.misc import get_channel_object, perform_trigger
from channels_interface.controllers.utils import get_channel_object
from channels_interface.controllers.dispatcher import Dispatcher
import asyncio
from core.utils.tracker import TrackerStore
import logging
from django.http.request import QueryDict
import json

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


def callback(request, **kwargs):
    logger.debug(f"params: {request.data}")
    logger.debug(f"kwargs: {kwargs}")
    tenant=request.data["tenant"]
    username=request.data["username"].lower()
    password=request.data["password"]
    token=request.data["token"]
    nonce1=request.data["nonce1"]    
    nonce1 = nonce1.replace(" ", "+")
    logger.debug(f"nonce1: {nonce1}")
    mobile_number=request.data["mobile_number"]    
    mobile_number = mobile_number.replace(" ", "+")
    logger.debug(f"mobile_number: {mobile_number}")
    nonce2=request.data["nonce2"]    
    nonce2 = nonce2.replace(" ", "+")
    logger.debug(f"nonce2: {nonce2}")
    ts=request.data["ts"]    
    ts = ts.replace(" ", "+")
    logger.debug(f"ts: {ts}")
    api_processor = ApiFulfilment(
                        {},
                        tenant,
                        api_name="API_INT_login",
                        cookies = {"tenant":tenant},
                        request=json.dumps({
                                                "username": username,
                                                "password": password,
                                                "tenant": tenant,
                                                "mobile_number": mobile_number,
                                                "ts": ts,
                                                "nonce1": nonce1,
                                                "nonce2": nonce2,
                                                "token": token    
                                            }),
                        log_api_req_res=False
                    )
    logger.debug(f"api_processor --->{api_processor}")
    result = api_processor.call_api()
    logger.debug(f"result ---> {result}")
    response = result.get("response")
    logger.debug(f"response ---> {response}")
    logger.debug(f"response cookies ..............{response.cookies}")
    cookies = response.cookies
    slot_bbc = cookies.get('bbc')
    slot_bbp = cookies.get('bbp')
    slot_bbetb = cookies.get('bbetb')
    logger.debug(f"Cookies Auth tokens --------------")
    logger.debug(f"slot_bbc: {slot_bbc}")
    logger.debug(f"slot_bbp: {slot_bbp}")
    logger.debug(f"slot_bbetb: {slot_bbetb}")
    if result["api_status_code"] == 200 or result["api_status_code"] == 201:
        return authentication(nonce1,mobile_number,tenant,slot_bbc,slot_bbp,slot_bbetb)
        # return Response(
        #     {"detail":"login successful","slot_abort":"no"},
        #     status=status.HTTP_200_OK
        # )
    else:
        return Response({"detail": "login failed","slot_abort":"yes"}, status=status.HTTP_403_FORBIDDEN)





class AuthCallBackSerializer(serializers.Serializer):
    tenant = serializers.CharField(max_length=50)
    mobile_number = serializers.CharField(max_length=50)
    nonce1 = serializers.CharField(max_length=200)
    #code = serializers.CharField(max_length=200)

class AuthFailure(Exception):
    pass


def authentication(nonce1,mobile_number,tenant,bbc_cookie,bbp_cookie,bbetb_cookie):
    logger.debug(f"bbetb_cookie: {bbetb_cookie}")
    channel_code, channel_id = get_channel_details(
        tenant=tenant,
        encrypted_mobile_number=mobile_number,
        nonce1=nonce1,
    )
    #code = serializer.validated_data.get("code")
    # cookies = request.COOKIES
    # bbc_cookie = cookies.get('bbc')
    # bbp_cookie = cookies.get('bbp')
    # # bbp_cookie = "etb-customer-tz"
    # bbetb_cookie = cookies.get('bbetb')
    logger.debug(f"bbetb_cookie: {bbetb_cookie}")
    intent = TrackerStore.get_slot(tenant, channel_id, "intent")
    bbc_cookie,bbp_cookie,bbetb_cookie = set_auth_status(channel_code, channel_id,  bbc_cookie,bbp_cookie,bbetb_cookie, tenant)
    proceed_to_authenticated_cj(channel_code, channel_id, intent, tenant)
    return close_page(bbc_cookie,bbp_cookie,bbetb_cookie)

def get_channel_details(tenant, encrypted_mobile_number, nonce1):
    """
    The get_channel_details function takes in a tenant, encrypted_mobile_number and nonce.
    It then decrypts the mobile number using the decrypt_mobile_number function.
    It then gets userdata from cache using the get function of cache module.
    If channel id or channel code is not present in userdata it raises an APIException with detail as &quot;userdata not present&quot; and code as &quot;invalid_userdata&quot;. 
    Else it returns channel code and channel id.
    
    :param tenant: Get the tenant specific encryption key
    :param encrypted_mobile_number: Get the mobile_number
    :param nonce1: Decrypt the mobile number
    :return: A tuple of channel_code and channel_id
    
    """
    mobile_number = decrypt_mobile_number(tenant, encrypted_mobile_number, nonce1)
    logger.warning(f'trying to get metadata for: {f"auth_{tenant}_{mobile_number}"}')
    userdata = cache.get(f"auth_{tenant}_{mobile_number}")
    logger.warning(f"userdata: {userdata}")
    channel_id = userdata.get("channel_id")
    channel_code = userdata.get("channel_code")
    if not all([channel_id, channel_code]):
        raise APIException(detail="userdata not present", code="invalid_userdata")
    return channel_code, channel_id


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


def set_auth_status(channel_code, channel_id,bbc_cookie,bbp_cookie,bbetb_cookie,tenant):
    """
    The set_auth_status function is used to set the authentication status of a user.
    It takes in the channel code, channel id, code and tenant as parameters.
    The function returns a token.
    
    :param channel_code: Determine which channel the user is using
    :param channel_id: Identify the channel
    :param code: Get the token from the auth server
    :param tenant: Get the correct configuration for the channel
    :param token: Set the token in the database
    :return: The token

    """
    dispatcher = Dispatcher(get_channel_object(channel_code, channel_id, tenant))
    try:
        #token, expiry = get_token(tenant, code)
        set_token(channel_id, tenant, bbc_cookie,bbp_cookie,bbetb_cookie)
        asyncio.run(dispatcher.utter_template("utter_login_success"))
    except Exception as e:
        logger.exception(e)
        asyncio.run(dispatcher.utter_template("utter_login_fail"))
    return bbc_cookie,bbp_cookie,bbetb_cookie

def set_token(channel_id, tenant, bbc_cookie,bbp_cookie,bbetb_cookie):
    """
    The set_token function is used to set the auth token for a given channel.
    It takes in three arguments:
        - channel_id: The ID of the channel that we are setting an auth token for.
        - tenant: The name of the tenant that we are setting an auth token for.
        - token: The actual value of the authentication token.
    
    :param channel_id: Identify the channel, which is used to store the auth token
    :param tenant: Identify the tenant
    :param token: Store the token in the tracker store
    :return: The token
    
    """
    logger.debug(f"Got auth token cookies: bbc-{bbc_cookie},bbp-{bbp_cookie},bbetb-{bbetb_cookie}")
    if not bbc_cookie or not bbp_cookie or not bbetb_cookie:
        raise AuthFailure
    TrackerStore.set_slot(tenant, channel_id, slot_bbc=bbc_cookie,slot_bbp=bbp_cookie,slot_bbetb=bbetb_cookie)

def proceed_to_authenticated_cj(channel_code, channel_id, intent, tenant):
    """
    The proceed_to_authenticated_cj function is used to proceed to the next intent after a user has successfully logged in.
    The function takes three arguments: channel_code, channel_id and intent. The first two are self-explanatory, but the third one requires some explanation.
    The 'intent' argument is used as a way of blacklisting certain intents from being proceeded to after login (e.g., if you don't want users proceeding directly 
    to an account balance checker or transaction history checker). This can be done by adding the name of that intent into the LOGIN_PROCEED_INTENT_BLACKLIST
    
    :param channel_code: Identify the channel that is being used
    :param channel_id: Identify the channel that the user is using to interact with our bot
    :param intent: Determine if the user is authenticated or not
    :param tenant: Identify the tenant
    :return: A string
  
    """
    login_proceed_blacklist = (
        TrackerStore.get_slot(tenant, channel_id, "LOGIN_PROCEED_INTENT_BLACKLIST")
        or ""
    )
    logger.debug(f"login_proceed_blacklist: {login_proceed_blacklist}")
    if intent not in login_proceed_blacklist.split(","):
        asyncio.run(
            perform_trigger(
                tenant,
                channel_id,
                channel_code,
                text=None,
                input_intent=intent,
                input_slots={},
            )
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

def process_query_dict(req):
    """
    The process_query_dict function takes a QueryDict object and returns the dict() method of that object.
    If the req parameter is not an instance of QueryDict, then it simply returns req.
    
    :param req: Get the request object
    :return: A dictionary of the request
    """
    return req.dict() if isinstance(req, QueryDict) else req