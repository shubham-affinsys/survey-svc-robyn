from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (GET_ACCOUNTS_FROM_CIF_API_SERVICE_NAME,
                                     GET_ACCOUNTS_FROM_CIF_SERVICE_REQUEST_ID,
                                     GET_ACCOUNTS_FROM_CIF_API_VERSION, COUNTRY_CODE, TIME_STAMP, SERVICE_REQ_VERSION,
                                     CHANNEL_ID
                                     )

logger = logging.getLogger(__name__)


def get_accounts_from_cif_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = GET_ACCOUNTS_FROM_CIF_SERVICE_REQUEST_ID
        header["apiVersion"] = GET_ACCOUNTS_FROM_CIF_API_VERSION
        header["serviceName"] = GET_ACCOUNTS_FROM_CIF_API_SERVICE_NAME
        request_id = header["requestUUId"]

        payload = {
            "data": {"customerId": data["user_cif"]},
            "header": header
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
