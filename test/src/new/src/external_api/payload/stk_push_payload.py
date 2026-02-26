from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (CHANNEL_ID,STK_PUSH_CALLBACK_URL)
from ...wrappers.onboarding.client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
import uuid
from ..utils.password_token import password_generator

logger = logging.getLogger(__name__)


def stk_push_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())[:10]
        password, timestamp = password_generator()

        payload = {
            "channelId": CHANNEL_ID,
            "password": password,
            "timestamp": timestamp,
            "amount": data.get("amount"),
            "phoneNumber": data.get("phoneNumber"),
            "callBackURL": STK_PUSH_CALLBACK_URL,
            "accountReference": data.get("accountReference"),
            "transactionDesc": data.get("transactionDesc")
        }
       
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
