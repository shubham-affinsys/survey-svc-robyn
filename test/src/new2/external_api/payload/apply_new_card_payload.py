from datetime import datetime
import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (APPLY_NEW_CARD_SERVICE_REQUEST_VERSION,
                                     APPLY_NEW_CARD_API_SERVICE_NAME,
                                     SERVICE_REQ_VERSION,
                                     TIME_STAMP,
                                     CHANNEL_ID,
                                     COUNTRY_CODE,
                                     APPLY_NEW_CARD_API_VERSION,
                                     APPLY_NEW_CARD_SERVICE_REQUEST_ID,
                                     )

logger = logging.getLogger(__name__)


def apply_new_card_payload(data: dict) -> tuple:
    base_header = {
        "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
        "serviceRequestVersion": SERVICE_REQ_VERSION,
        "channelId": CHANNEL_ID,
        "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
        "countryCode": COUNTRY_CODE,
    }
    header = base_header
    header["serviceRequestVersion"] = APPLY_NEW_CARD_SERVICE_REQUEST_VERSION
    header["apiVersion"] = APPLY_NEW_CARD_API_VERSION
    header["serviceRequestId"] = APPLY_NEW_CARD_SERVICE_REQUEST_ID
    header["serviceName"] = APPLY_NEW_CARD_API_SERVICE_NAME
    request_id = header["requestUUId"]

    if data and type(data) is dict:
        payload = {
            "data": {
                "serviceName": APPLY_NEW_CARD_API_SERVICE_NAME,
                "cardNumber": "",
                "expiryDate": "",
                "accountNumber": data['account_number'],
                "cardType": data['card_type'],
                "cardSubType": data['card_sub_type'],
                "cardPin": "",
            },
            "header": header
        }
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
