import uuid
from datetime import datetime
import random
import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import COUNTRY_CODE, TIME_STAMP, CHANNEL_ID, SERVICE_REQ_VERSION
from ..config.journey_config import (DEDUP_CHECK_API_VERSION,
                                     DEDUP_CHECK_SERVICE_REQUEST_ID,
                                     DEDUP_CHECK_API_SERVICE_NAME)
from ...wrappers.onboarding.client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
from ..utils.password_token import password_generator

logger = logging.getLogger(__name__)



def finalize_agreement_payload(data: dict) -> tuple:
    if isinstance(data, dict) and data:
        logger.info(f"the data is ------------ {data}")
        request_id = str(uuid.uuid4())[:10]
        password, timestamp = password_generator()
        payload = {
            "messageId": uuid.uuid4().hex[:10],
            "channelId": CHANNEL_ID,
            "password": password,
            "timestamp": timestamp,
            "profitsAccountNumber": data.get("profitsAccountNumber", ""),
            "profitsAccountCd": data.get("profitsAccountCd", ""),
            "customerCDigit": data.get("customerCDigit", ""),
            "customerId": data.get("customerId", ""),
            "outAgreementTmstamp": data.get("outAgreementTmstamp", ""),
            "currency": "22"
        }
        logger.info(f"This is the generated payload ---- {payload}")
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
