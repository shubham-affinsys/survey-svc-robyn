import logging
from datetime import datetime

import pytz
from rest_framework import status

from lib.exception_handling import StandardException
from ..config.journey_config import CHANNEL_ID, COUNTRY_CODE, TIME_STAMP, SERVICE_REQ_VERSION
from ..config.journey_config import (TPIN_CHECK_SERVICE_REQUEST_ID,
                                     TPIN_CHECK_API_SERVICE_NAME,
                                     TPIN_CHECK_API_VERSION,
                                     BILLER_ID,
                                     TPIN_LOOKUP_TYPE)


logger = logging.getLogger(__name__)


def tpin_check_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = TPIN_CHECK_SERVICE_REQUEST_ID
        header["serviceName"] = TPIN_CHECK_API_SERVICE_NAME
        header["billerId"] = BILLER_ID
        header["apiVersion"] = TPIN_CHECK_API_VERSION
        request_id = header["requestUUId"]

        logger.info(f"Request data for tpin check payload: {data}")

        payload = {
            "header": header,
            "data": {
                "lookupType": data["lookup_type"],
                "lookupValue": data["lookup_value"]
                },

        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
