import json
import logging
import requests
import urllib3
from .bypass_response.bypass_clarify_api_name import SUCCESS_BYPASS_CLARIFY_NAME_API
from .payload.clarify_api_payload_name import clarify_name_payload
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
                               Timeout,
                               API_HEADERS, DATA_KEY_MISSING, MALFORMED_API_RESPONSE, FAILED
                               )
from .config.api_logger import coblogger
from .config.journey_config import (
    VERIFY_SSL,
    ENABLE_API_LOGGING,
    BYPASS_CLARIFY_API,
    CLARIFY_ENDPOINT,
    CLARIFY_TIMEOUT
)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

CLARIFY_API_NAME = ' Clarify API'


@timeit
def clarify_api_name(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_CLARIFY_API:
        logger.warning(f"{CLARIFY_API_NAME} bypassed")
        return SUCCESS_BYPASS_CLARIFY_NAME_API
    else:
        url = CLARIFY_ENDPOINT
        body, request_id = clarify_name_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CLARIFY_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {CLARIFY_API_NAME}")
            logger.info(f"CLARIFY = {external_reference}")
            logger.info(f"CLARIFY API = {internal_reference} - {request_id}")
            logger.info(f"{CLARIFY_API_NAME} - URL : {url}")
            logger.info(f"{CLARIFY_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     timeout=CLARIFY_TIMEOUT)

            logger.info(f"{CLARIFY_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{CLARIFY_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "total" in res:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=CLARIFY_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )
                    return {
                        "status": SUCCESS,
                        "details": res,
                        "message": "Information fetched successfully from clarify api name",
                    }
                elif "responseType" in res:
                    if res["responseType"] == "Timeout":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CLARIFY_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=STANDARD_EXCEPTION,
                            )
                        return {"status": FAILED, "message": "clarify api timeout"}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=CLARIFY_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=MALFORMED_API_RESPONSE,
                        )
                    return {"status": FAILED, "message": MALFORMED_API_RESPONSE}


            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CLARIFY_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{CLARIFY_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CLARIFY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{CLARIFY_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CLARIFY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{CLARIFY_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CLARIFY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
