from datetime import datetime
import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (CHANNEL_ID,
                                     GET_CIF_FROM_MOBILE_API_SERVICE_NAME,
                                     GET_CIF_FROM_MOBILE_SERVICE_REQUEST_ID,
                                     COUNTRY_CODE,
                                     TIME_STAMP,
                                     SERVICE_REQ_VERSION
                                     )

logger = logging.getLogger(__name__)


def get_cif_from_mobile_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = GET_CIF_FROM_MOBILE_SERVICE_REQUEST_ID
        header["serviceName"] = GET_CIF_FROM_MOBILE_API_SERVICE_NAME
        request_id = header["requestUUId"]

        payload = {
            "data": {"mobileNo": data["mobile_number"]},
            "header": header
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
