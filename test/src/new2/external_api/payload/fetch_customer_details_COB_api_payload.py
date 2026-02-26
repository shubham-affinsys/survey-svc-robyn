from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging

from ...external_api.config.journey_config import (FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_ID,
                                                   FETCH_CUSTOMER_DETAILS_API_VERSION,
                                                   FETCH_CUSTOMER_DETAILS_API_SERVICE_NAME,
                                                   COUNTRY_CODE,
                                                   TIME_STAMP,
                                                   CHANNEL_ID,
                                                   SERVICE_REQ_VERSION)

logger = logging.getLogger(__name__)


def fetch_customer_details_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_ID
        header["apiVersion"] = FETCH_CUSTOMER_DETAILS_API_VERSION
        header["serviceName"] = FETCH_CUSTOMER_DETAILS_API_SERVICE_NAME
        request_id = header["requestUUId"]

        payload = {
            "data": {"customerId": data["user_cif"]},
            "header": header
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
