import json
import logging
import os
from datetime import datetime

import pytz
import requests

from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from ...wrappers.onboarding.payload_constructor.retail.download_application_payload import \
    download_application_picsum_payload

from ...external_api.config.constants import SUCCESS, CURRENT_TENANT, ERROR
from ...external_api.config.journey_config import TIME_STAMP, BYPASS_DOWNLOAD_APPLICATION_PICSUM_API
from ...external_api.bypass_response.bypass_picsum_response import SUCCESS_BYPASS_PICSUM_API

logger = logging.getLogger(__name__)
API_HEADERS = {"Content-Type": "application/json"}
DOWNLOAD_APPLICATION_PICSUM_API_NAME = "Download Application Picsum API"


def download_application(headers: dict, internal_reference: str, identity: dict, query_params: dict):
    logger.info("Inside Download Application Wrapper Function")
    tenant = identity["tenant"]
    request_by_username = identity["request_by_username"]
    request_by_uuid = identity["request_by_uuid"]
    provider = identity["provider"]

    application_data = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
    additional_data = application_data["additional_data"]

    logger.info(f"Additional Data: {application_data['additional_data']}")
    logger.info(f"Additional data type: {type(application_data['additional_data'])}")
    logger.info(f"Product_name ->>>>> {application_data['product_name']}")

    req_data = application_data['data']
    download_picsum_payload = download_application_picsum_payload(data=req_data,
                                                                  product_name=application_data['product_name'],
                                                                  product_key=application_data['product_key'],
                                                                  TENANT=tenant,
                                                                  customer_type=application_data["customer_type"],
                                                                  internal_reference=internal_reference,
                                                                  additional_data=additional_data
                                                                  )
    PICSUM_HOST = os.environ.get("PICSUM_HOST")
    PICSUM_PORT = os.environ.get("PICSUM_PORT")

    PICSUM_URL = f"http://{PICSUM_HOST}:{PICSUM_PORT}/picsumsvc/generate/pdf/"
    if BYPASS_DOWNLOAD_APPLICATION_PICSUM_API:
        logger.warning(f"{DOWNLOAD_APPLICATION_PICSUM_API_NAME} download appplication bypassed")
        return SUCCESS_BYPASS_PICSUM_API
    try:
        logger.info(f"PICSUM_URL: {PICSUM_URL}")
        logger.info(f"DOWNLOAD_APPLICATION_PAYLOAD: {json.dumps(download_picsum_payload)}")

        picsum_response = requests.post(
            url=PICSUM_URL,
            data=json.dumps(download_picsum_payload),
            cookies={"tenant": CURRENT_TENANT},
            headers=API_HEADERS)
        logger.info(f"DOWNLOAD_APPLICATION_PICSUM_RESPONSE: {picsum_response.text}")
        additional_data["download_application_picsum_response"] = json.loads(picsum_response.text)
        logger.info(f"Additional Data: {additional_data}")

        record_update = {
            "internal_reference": internal_reference,
            "additional_data": additional_data,
            "tenant": tenant,
            "version_no": application_data["version_no"],
            "last_action": "EDIT",
            "last_action_performed_by": identity['request_by_username'],
            "last_action_by_provider": identity['provider'],
            "last_action_performed_by_uuid": identity['request_by_uuid'],
            "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "last_modified_by_uuid": identity['request_by_uuid'],
            "last_modified_by": identity['request_by_username'],
            "last_modified_by_provider": identity['provider'],
            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
        }
        response = edit_application_helper(data=record_update,
                                           identity=identity,
                                           action='EDIT',
                                           change_summary=f'Picsum Response update'
                                           )
        if "result" in picsum_response:
            return {"status": SUCCESS,
                    "details": json.loads(picsum_response.text)}
        else:
            return {"status": ERROR,
                    "details": json.loads(picsum_response.text),
                    "message": "Picsum Failed"}

    except Exception as error:
        return {"status": ERROR,
                "details": error,
                "message": "World Check Picsum Failed due to exception"}
