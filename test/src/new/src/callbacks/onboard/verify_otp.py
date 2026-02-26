from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
from metadata.client import get_journey_conf


logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "bbmaster"
OTP_BASE_URL = get_journey_conf(tenant, "OTP_BASE_URL", default="http://bud-core-otp-svc-svc:8509")

class VerifyOtpSerializer(serializers.Serializer):
    id = serializers.CharField(required=True,max_length=50)
    token=serializers.CharField(required=True,max_length=50)

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")
    url = f"{OTP_BASE_URL}/internal/verify"
    serializer = VerifyOtpSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    if serializer.is_valid():
        logger.info(f"Validated Data -------- {serializer.validated_data}")
    logger.info(f"Serializer failed")


    id = serializer.validated_data.get("id")
    token = serializer.validated_data.get("token")
    
    data={
        "id": id,
        "token": token,
        "tenant": tenant
}
    headers = {
        "Content-Type" : "application/json",
        "Cookie" : "tenant=bbmaster",
    }
    logger.info(f"Payload for verify otp : {data}")
    verify_otp_response = requests.post(url, data=json.dumps(data), headers=headers)

    logger.info(f"verify otp response status: {verify_otp_response.status_code}")
    logger.debug(f"verify otp response body: {verify_otp_response.text}")

    if verify_otp_response.status_code == 200:
        try:
            response_body = verify_otp_response.json()
            return Response(response_body, status=status.HTTP_200_OK)
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON response from verify OTP.")
            return Response({"detail": "Invalid response from verify OTP."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    elif verify_otp_response.status_code >= 500:
        logger.error("Status code in 5XX")
        return Response(verify_otp_response.json(), status=verify_otp_response.status_code)
    else:
        logger.error("Status code other than 5XX and 2XX")
        return Response(verify_otp_response.json(), status=verify_otp_response.status_code)