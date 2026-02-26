from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import COUNTRY_CODE, TIME_STAMP, CHANNEL_ID, SERVICE_REQ_VERSION
from ..config.journey_config import (DEDUP_CHECK_API_VERSION,
                                     DEDUP_CHECK_SERVICE_REQUEST_ID,
                                     DEDUP_CHECK_API_SERVICE_NAME,
                                     CHANNEL_ID)
import uuid
from ..utils.password_token import password_generator

logger = logging.getLogger(__name__)


def dedup_check_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())[:10]
        password, timestamp = password_generator()
        payload = {
            "data": {
                "channelId": CHANNEL_ID,
                "timestamp": timestamp,
                "phoneNumber": data.get("phone_number"),
                "password": password,
                "requestId": request_id
            },
        }
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
