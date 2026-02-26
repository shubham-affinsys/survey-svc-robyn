from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import (CHANNEL_ID,
                                     SECONDARY_ACCOUNT_CREATION_API_VERSION,
                                     SECONDARY_ACCOUNT_CREATION_SERVICE_NAME,
                                     SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_ID, COUNTRY_CODE, TIME_STAMP,
                                     SERVICE_REQ_VERSION)

logger = logging.getLogger(__name__)


def secondary_account_creation_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        base_header = {
            "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
            "serviceRequestVersion": SERVICE_REQ_VERSION,
            "channelId": CHANNEL_ID,
            "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
            "countryCode": COUNTRY_CODE,
        }
        header = base_header
        header["serviceRequestId"] = SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_ID
        header["apiVersion"] = SECONDARY_ACCOUNT_CREATION_API_VERSION
        header["serviceName"] = SECONDARY_ACCOUNT_CREATION_SERVICE_NAME
        header["channelId"] = CHANNEL_ID
        request_id = header["requestUUId"]

        payload = {
            "header": header,
            "data": {
                "requestId": "ACC",
                "customerId": data["cif"],
                "firstName": data["first_name"],
                "lastName": data["last_name"],
                "branchCode": data["sol_id"],
                "schemeCode": data["scheme_code"],
                "schemeType": data["scheme_type"],
                "glSubheadCode": data["gl_sub_head_code"],
                "acctCurrency": data["acct_currency"],
                "frequencyOfStatement": data["frequency_of_statement"],
                "statementDeliveryChannel": data["statement_delivery_channel"],
                "requireStatementDelivery": data["require_statement_delivery"],
                "signatureBase64": data["signature_base_64"],
                "makerId": data["maker_id"],
                "verifierId": data["verifier_id"],
                "cobApplicationId": data["cob_application_number"],
            },
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
