import json
import logging
import requests
import urllib3
from .bypass_response.bypass_profits_file_upload_api import SUCCESS_BYPASS_PROFITS_FILE_UPLOAD_API
from .payload.profits_file_upload_payload import profits_file_upload_payload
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
    BYPASS_PROFITS_FILE_UPLOAD_API,
    PROFITS_FILE_UPLOAD_ENDPOINT,
    PROFITS_FILE_UPLOAD_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

PROFITS_FILE_UPLOAD_API_NAME = 'PROFITS FILE UPLOAD API'


@timeit
def profits_file_upload(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_PROFITS_FILE_UPLOAD_API:
        logger.warning(f"{PROFITS_FILE_UPLOAD_API_NAME} bypassed")
        return SUCCESS_BYPASS_PROFITS_FILE_UPLOAD_API
    else:
        url = PROFITS_FILE_UPLOAD_ENDPOINT
        body, request_id = profits_file_upload_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=PROFITS_FILE_UPLOAD_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {PROFITS_FILE_UPLOAD_API_NAME}")
            logger.info(f"PROFITS FILE UPLOAD API = {external_reference}")
            logger.info(f"PROFITS FILE UPLOAD API = {internal_reference} - {request_id}")
            logger.info(f"{PROFITS_FILE_UPLOAD_API_NAME} - URL : {url}")
            logger.info(f"{PROFITS_FILE_UPLOAD_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=PROFITS_FILE_UPLOAD_TIMEOUT)

            # logger.info(f"{PROFITS_FILE_UPLOAD_API_NAME} Status Code : {response.status}")
            logger.info(f"{PROFITS_FILE_UPLOAD_API_NAME} Response :  {response.text}")

            res = json.loads(response.text)

            status = res.get("status")
            status_description = res.get("statusDescription", "").lower()
            file_category = res.get("fileCategory", "")

            if status == "Success" and status_description == "operation completed successfully" and file_category == "1":
                # Success case
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=PROFITS_FILE_UPLOAD_API_NAME,
                        stage=RESPONSE,
                        status=SUCCESS,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {
                    "status": SUCCESS,
                    "details": res,
                    "message": "Profits File Upload Successful",
                }

            elif status == "failed" and status_description == "the operation completed unsuccessfully." and file_category == "0":
                # Failed case
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=PROFITS_FILE_UPLOAD_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=res.get("message", "All steps executed with issues."),
                    )
                return {
                    "status": FAILED,
                    "details": res,
                    "message": res.get("message", "All steps executed with issues."),
                }

            else:
                # Handling malformed or unexpected responses
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=PROFITS_FILE_UPLOAD_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=MALFORMED_API_RESPONSE,
                    )
                return {"status": FAILED, "message": MALFORMED_API_RESPONSE}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{PROFITS_FILE_UPLOAD_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=PROFITS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{PROFITS_FILE_UPLOAD_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=PROFITS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{PROFITS_FILE_UPLOAD_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=PROFITS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
