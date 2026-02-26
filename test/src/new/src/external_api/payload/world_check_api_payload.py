import logging
from datetime import datetime

import pytz
from rest_framework import status

from lib.exception_handling import StandardException
from ..config.journey_config import CHANNEL_ID, COUNTRY_CODE, TIME_STAMP, SERVICE_REQ_VERSION
from ..config.journey_config import (WORLD_CHECK_SERVICE_REQUEST_ID,
                                     WORLD_CHECK_API_SERVICE_NAME,
                                     WORLD_CHECK_API_VERSION,
                                     WORLD_CHECK_GROUP_ID)
from ..utils.world_check_country_list import WORLD_CHECK_COUNTRY_LIST

logger = logging.getLogger(__name__)


def full_name(firstname, middle_name, lastname):
    if middle_name == "":
        fullname = firstname + " " + lastname
    else:
        fullname = firstname + " " + middle_name + " " + lastname

    return fullname


def world_check_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = WORLD_CHECK_SERVICE_REQUEST_ID
        header["serviceName"] = WORLD_CHECK_API_SERVICE_NAME
        header["channelId"] = CHANNEL_ID
        header["apiVersion"] = WORLD_CHECK_API_VERSION
        request_id = header["requestUUId"]
        preferred_address_country = WORLD_CHECK_COUNTRY_LIST[data["preferred_address_country"]]
        nationality = WORLD_CHECK_COUNTRY_LIST[data["nationality"]]
        logger.info(f"Request data for world check payload: {data}")

        gender = "MALE" if data["gender"] == "M" else ("FEMALE" if data["gender"] == "F" else "")
        payload = {
            "header": header,
            "data": {
                "groupId": WORLD_CHECK_GROUP_ID,
                "entityType": "INDIVIDUAL",
                "caseId": "",
                "providerTypes": [{"Provider": "WATCHLIST"}],
                "caseScreeningState": {"WATCHLIST": "INITIAL"},
                "name": full_name(data["first_name"], data["middle_name"], data["last_name"]),
                "nameTransposition": False,
                "secondaryFields": {
                    "SFCT_1": {"value": gender},
                    "SFCT_2": {
                        "dateTimeValue": {
                            "timelinePrecision": "ON",
                            "pointInTimePrecision": "DAY",
                            "utcDateTime": data["date_of_birth"],
                            "timeZone": "null",
                        }
                    },
                    "SFCT_3": {"value": preferred_address_country},
                    "SFCT_4": {"value": ""},
                    "SFCT_5": {"value": nationality},
                },
            },
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
