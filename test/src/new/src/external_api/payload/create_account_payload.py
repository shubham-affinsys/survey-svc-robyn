from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import COUNTRY_CODE, TIME_STAMP, CHANNEL_ID, SERVICE_REQ_VERSION
from ..config.journey_config import (CHANNEL_ID)
from ...wrappers.onboarding.client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
import uuid
from ..utils.password_token import password_generator

logger = logging.getLogger(__name__)


def create_account_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id= str(uuid.uuid4())[:10]
        password, timestamp = password_generator()
        payload = {
            "messageId":request_id,
            "channelId": CHANNEL_ID,
            "password": password,
            "timestamp": timestamp,
            "customerCDigit": data.get("customerCDigit"),
            "customerId": data.get("customerId"),
            "currencyId": data.get("currencyId"),
            "currencyDesc":data.get("currencyDesc"),
            "productId": data.get("productId"),
            "customerFullname":data.get("customerFullname"),
            "profitsAccountCd": data.get("profitsAccountCd"),
            "profitsAccountNumber": data.get("profitsAccountNumber"),
            "inAccTypeGenericDetailSerialNum": data.get("inAccTypeGenericDetailSerialNum"),
            "inAddExcesLimitLnsInterestIdInterest": data.get("inAddExcesLimitLnsInterestIdInterest"),
            "inCrnLnsInterestIdInterest": data.get("inCrnLnsInterestIdInterest"),
            "inDbLnsInterestIdInterest": data.get("inDbLnsInterestIdInterest"),
            "inCustCategGenericDetailSerialNum": data.get("inCustCategGenericDetailSerialNum"),
            "inDepositAccountDepositType": data.get("inDepositAccountDepositType"),
            "inDepositAccountStatementIssFreq": data.get("inDepositAccountStatementIssFreq")
        }
        
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
