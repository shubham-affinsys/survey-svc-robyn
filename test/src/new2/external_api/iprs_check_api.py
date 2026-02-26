import json
import logging
import requests
import urllib3
from .bypass_response.bypass_iprs_check_api import SUCCESS_BYPASS_IPRS_CHECK_API
from .payload.iprs_check_payload import iprs_check_payload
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
    BYPASS_IPRS_CHECK_API,
    IPRS_CHECK_ENDPOINT,
    IPRS_CHECK_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

IPRS_CHECK_API_NAME = 'IPRS Check API'


@timeit
def iprs_check(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_IPRS_CHECK_API:
        logger.warning(f"{IPRS_CHECK_API_NAME} bypassed")
        return SUCCESS_BYPASS_IPRS_CHECK_API
    else:
        url = IPRS_CHECK_ENDPOINT
        body, request_id = iprs_check_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=IPRS_CHECK_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {IPRS_CHECK_API_NAME}")
            logger.info(f"IPRS_API = {external_reference}")
            logger.info(f"IPRS_API = {internal_reference} - {request_id}")
            logger.info(f"{IPRS_CHECK_API_NAME} - URL : {url}")
            logger.info(f"{IPRS_CHECK_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=IPRS_CHECK_TIMEOUT)

            # logger.info(f"{IPRS_CHECK_API_NAME} Status Code : {response.status}")
            logger.info(f"{IPRS_CHECK_API_NAME} Response :  {response.text}")

            res = json.loads(response.text)

            status = res.get("status")
            if isinstance(status, bool) and status:  # Happy path
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=IPRS_CHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {
                    "status": SUCCESS,
                    "details": res,
                    "message": "IPRS Check Successful",
                }

            elif isinstance(status, str) and status.lower() == "failed":  # Failed status
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=IPRS_CHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=res.get("message", "IPRS Check Failure"),
                    )
                return {
                    "status": FAILED,
                    "details": res,
                    "message": res.get("message", "IPRS Check Failure"),
                }
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=IPRS_CHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=MALFORMED_API_RESPONSE,
                    )
                return {"status": FAILED, "message": MALFORMED_API_RESPONSE}

            # else:
            #     if ENABLE_API_LOGGING:
            #         coblogger.log_apis(
            #             tenant=tenant,
            #             request_id=request_id,
            #             session_id=session_id,
            #             internal_reference=internal_reference,
            #             external_reference=external_reference,
            #             api=IPRS_CHECK_API_NAME,
            #             stage=RESPONSE,
            #             status=response.status_code,
            #             data=response.text,
            #             endpoint=url,
            #             exception=API_STATUS_OTHER_THAN_200,
            #         )
            #     return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{IPRS_CHECK_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=IPRS_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{IPRS_CHECK_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=IPRS_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{IPRS_CHECK_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=IPRS_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
