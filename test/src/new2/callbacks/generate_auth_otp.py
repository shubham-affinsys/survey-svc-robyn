from rest_framework import status
from rest_framework.response import Response
from core.utils.process_api import ApiFulfilment
import logging, json

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


def callback(request, **kwargs):
    logger.debug(f"params: {request.data}")
    logger.debug(f"kwargs: {kwargs}")
    tenant=kwargs["tenant"]
    nonce1=request.GET["nonce1"]
    nonce1 = nonce1.replace(" ", "+") ##nonce1 is hashed 
    logger.debug(f"nonce1: {nonce1}")
    mobile_number=request.GET["mobile_number"]

    logger.debug(f"mobile_number: {mobile_number}")

    api_processor = ApiFulfilment(
                        {},
                        tenant,
                        api_name="API_INT_generate_auth_otp",
                        cookies = {"tenant":tenant },
                        request=json.dumps(
                                            {
                                                "mobile_number": mobile_number,
                                                "nonce1": nonce1,
                                                "otp_string": "OTP Sent."
                                            }),
                        log_api_req_res=True,
                    )
    result = api_processor.call_api()


    if result["api_status_code"] == 200 or result["api_status_code"] == 201:
        return Response(
            {"detail":"OTP Sent Successfully.","slot_abort":"no","slot_otp_is_generated":"yes"},
            status=status.HTTP_200_OK
        )
    elif result["api_status_code"] < 500:
        msg = result['response'].json().get("errors")
        msg = msg[0]["detail"]
        if not msg:
            msg = "Technical Issue! OTP generation Failed"
        return Response({"detail": msg,"slot_abort":"yes","slot_otp_is_generated":"no"}, status=status.HTTP_403_FORBIDDEN)
    else:
        msg = "Technical Issue! OTP generation Failed"
        return Response({"detail": msg,"slot_abort":"yes","slot_otp_is_generated":"no"}, status=status.HTTP_403_FORBIDDEN)