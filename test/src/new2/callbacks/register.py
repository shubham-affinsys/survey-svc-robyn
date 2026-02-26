from rest_framework import status
from rest_framework.response import Response
from core.utils.process_api import ApiFulfilment
import logging, json

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


def callback(request, **kwargs):
    logger.debug(f"data: {request.data}")
    logger.debug(f"kwargs: {kwargs}")
    tenant=request.data["tenant"]
    logger.debug(f"tenant: {tenant}")
    username=request.data["username"].lower()
    logger.debug(f"username: {username}")
    password1=request.data["password1"]
    logger.debug(f"password1: {password1}")
    password2=request.data["password2"]
    logger.debug(f"password2: {password2}")
    # codes=request.data["codes"]
    # logger.debug(f"codes: {codes}")
    # code =[]
    # code.append(codes)
    otp=request.data["otp"]
    logger.debug(f"otp: {otp}")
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
                        api_name="API_INT_check_common_password",
                        cookies = {"tenant":tenant },
                        request=json.dumps(
                                            {
                                                "password": password1
                                            }),
                        log_api_req_res=False,
                    )
    result = api_processor.call_api()
    if result["api_status_code"] == 200 or result["api_status_code"] == 201:
        pass
    else:
        return Response({"detail": "PIN is too common. Please try with unique PIN.","slot_abort":"yes"}, status=status.HTTP_403_FORBIDDEN)

    api_processor = ApiFulfilment(
                        {},
                        tenant,
                        api_name="API_INT_register",
                        cookies = {"tenant":tenant},
                        request=json.dumps({
                                            "username": username,
                                            "password1": password1,
                                            "password2": password2,
                                            "mobile_number": mobile_number,
                                            "ts": ts,
                                            "nonce1": nonce1,
                                            "nonce2": nonce2,
                                            "otp": otp,
                                            "channel_id": mobile_number,
                                            "channel_name": "webchat"
                                            
                        }),
                        log_api_req_res=False
                    )
    result = api_processor.call_api()
    if result["api_status_code"] == 200 or result["api_status_code"] == 201:
        return Response(
            {"detail":"Registration Successfull","slot_abort":"no"},
            status=status.HTTP_200_OK
        )
    elif result["api_status_code"] < 500:
        msg = result['response'].json().get("errors")
        logger.debug(f"messagg: {msg}")
        msg = msg[0]["detail"]
        if not msg:
            msg = "Technical Issue! Registration Failed"
        return Response({"detail": msg,"slot_abort":"yes"}, status=status.HTTP_403_FORBIDDEN)
    else:
        msg = "Technical Issue! Registration Failed"
        return Response({"detail": msg,"slot_abort":"yes"}, status=status.HTTP_403_FORBIDDEN)