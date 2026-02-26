from datetime import datetime
import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (TIME_STAMP,
                                     APPLY_CHEQUEBOOK_SERVICE_REQUEST_VERSION,
                                     APPLY_CHEQUEBOOK_API_VERSION,
                                     APPLY_CHEQUEBOOK_SERVICE_REQUEST_ID,
                                     APPLY_CHEQUEBOOK_API_SERVICE_NAME,
                                     APPLY_CHEQUEBOOK_API_REMARKS,
                                     CHANNEL_ID,
                                     SERVICE_REQ_VERSION,
                                     COUNTRY_CODE)

logger = logging.getLogger(__name__)


def apply_chequebook_payload(data: dict) -> tuple:
    base_header = {
        "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
        "serviceRequestVersion": APPLY_CHEQUEBOOK_API_VERSION,
        "channelId": CHANNEL_ID,
        "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
        "countryCode": COUNTRY_CODE,
    }
    header = base_header
    header["serviceRequestVersion"] = APPLY_CHEQUEBOOK_SERVICE_REQUEST_VERSION
    header["apiVersion"] = "1.0"
    header["serviceRequestId"] = APPLY_CHEQUEBOOK_SERVICE_REQUEST_ID
    header["serviceName"] = APPLY_CHEQUEBOOK_API_SERVICE_NAME
    request_id = header["requestUUId"]
    logger.info(f"APPLY_CHEQUEBOOK_API_REMARKS-->{APPLY_CHEQUEBOOK_API_REMARKS}")
    if data and type(data) is dict:
        payload = {
            "header": header,
            "data": {
                "acctId": data['account_number'],
                "branchId": data['sol_id'],
                "numberOfLeaves": data['no_of_leaves'],
                "remarks": "COB Checkbook Request",
                "designType": "",
                "valueDate": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            }
        }
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
