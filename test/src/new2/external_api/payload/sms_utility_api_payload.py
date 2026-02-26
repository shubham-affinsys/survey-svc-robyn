import logging
from datetime import datetime
import uuid
import pytz
from rest_framework import status

from lib.exception_handling import StandardException
from ..config.journey_config import (SMS_UTILITY_SERVICE_REQUEST_ID,
                                     CHANNEL_ID,
                                     SMS_UTILITY_API_VERSION,
                                     SMS_UTILITY_API_SERVICE_NAME, COUNTRY_CODE, TIME_STAMP, SERVICE_REQ_VERSION)

logger = logging.getLogger(__name__)
from ..utils.password_token import password_generator

def sms_utility_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id= str(uuid.uuid4())[:10]
        payload = {
            "id": request_id,
            "phone": data.get("mobile_number"),
            "sender": "HF",
            "text": data.get("message"),
        }
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
