import json
import logging
import requests
import urllib3
from .bypass_response.bypass_kra_pin_check_api import SUCCESS_BYPASS_KRA_PIN_CHECK_API
from .payload.kra_pin_check_payload import kra_pin_check_payload
from lib.exception_handling import StandardException
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               STANDARD_EXCEPTION,
                               SUCCESS,
                               API_HEADERS, DATA_KEY_MISSING, MALFORMED_API_RESPONSE, FAILED
                               )
from .config.api_logger import coblogger
from .config.journey_config import (
    VERIFY_SSL,
    ENABLE_API_LOGGING,
    BYPASS_KRA_PIN_CHECK_API,
    KRA_PIN_CHECK_ENDPOINT,
    KRA_PIN_CHECK_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

KRA_PINCHECK_API_NAME = 'KRA PIN CHECK API'


@timeit
def kra_pin_check(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_KRA_PIN_CHECK_API:
        logger.warning(f"{KRA_PINCHECK_API_NAME} bypassed")
        return SUCCESS_BYPASS_KRA_PIN_CHECK_API
    else:
        url = KRA_PIN_CHECK_ENDPOINT
        body, request_id = kra_pin_check_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=KRA_PINCHECK_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {KRA_PINCHECK_API_NAME}")
            logger.info(f"KRA_PIN_API = {external_reference}")
            logger.info(f"KRA_PIN_API = {internal_reference} - {request_id}")
            logger.info(f"{KRA_PINCHECK_API_NAME} - URL : {url}")
            logger.info(f"{KRA_PINCHECK_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=KRA_PIN_CHECK_TIMEOUT)

            logger.info(f"{KRA_PINCHECK_API_NAME} Response :  {response.text}")
            # logger.info(f"{KRA_PINCHECK_API_NAME} Status Code : {response.status}")

            # if response.error_code == 403:
            #     return {"status": FAILED,
            #             "message": "Timestamp is not within the valid range."
            #             }

            res = json.loads(response.text)
            # if res["status"]:
            if res.get("status") == "OK" and res.get("responseCode") == "30000":
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=KRA_PINCHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {
                    "status": SUCCESS,
                    "details": res,
                    "message": "KRA Pin Check Successful",
                }
            # Handle invalid ID case
            if res.get("status") == "NOK" and res.get("responseCode") == "30002":
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=KRA_PINCHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=res.get("message", ""),
                    )
                return {
                    "status": FAILED,
                    "details": res,
                    "message": "Invalid ID",
                }
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=KRA_PINCHECK_API_NAME,
                        stage=RESPONSE,
                        status=None,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {
                    "status": FAILED,
                    "message": "Unexpected response from KRA PIN Check API"
                }

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{KRA_PINCHECK_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=KRA_PINCHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{KRA_PINCHECK_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=KRA_PINCHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{KRA_PINCHECK_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=KRA_PINCHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
