from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
import uuid
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "bbmaster"
OTP_BASE_URL = get_journey_conf(tenant, "OTP_BASE_URL", default="http://bud-core-otp-svc-svc:8509")

class GenerateOtpSerializer(serializers.Serializer):
    channel_id = serializers.CharField(required=True, max_length=50)
    mobile_no = serializers.CharField(required=True, max_length=50)

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")
    
    url = f"{OTP_BASE_URL}/internal/generate"
    serializer = GenerateOtpSerializer(data=request.data)
    
    if not serializer.is_valid():
        logger.error(f"Validation errors: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    logger.info(f"Validated Data -------- {serializer.validated_data}")

    channel_id = serializer.validated_data.get("channel_id")
    mobile_no = serializer.validated_data.get("mobile_no")
    # message = "Dear Customer,Your OTP for authenticating into the system is:{0},Do not share this OTP with anyone.Regards,HFC Ltd"
    message = "{0}"


    
    data = {
        "phone": mobile_no,
        "channel_id": str(uuid.uuid4()),
        "otp_string": message,
        "tenant": tenant
    }
    
    headers = {
        "Content-Type": "application/json",
        "Cookie": "tenant=hfc",
    }
    
    logger.info(f"Payload for generate otp: {data}")
    
    try:
        generate_otp_response = requests.post(url, data=json.dumps(data), headers=headers)
        # generate_otp_response.raise_for_status()  # Raise HTTPError for bad responses (4xx and 5xx)
        
        logger.info(f"Generate OTP response status: {generate_otp_response.status_code}")
        logger.debug(f"Generate OTP response body: {generate_otp_response.text}")

        try:
            response_body = generate_otp_response.json()
            return Response(response_body, status=status.HTTP_200_OK)
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON response from Generate OTP.")
            return Response({"detail": "Invalid response format from Generate OTP."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    except requests.exceptions.HTTPError as http_err:
        logger.error(f"HTTP error occurred: {http_err}")
        return Response({"detail": "Error occurred while making the request."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    except requests.exceptions.RequestException as req_err:
        logger.error(f"Request error occurred: {req_err}")
        return Response({"detail": "Request error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
        return Response({"detail": "An unexpected error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)