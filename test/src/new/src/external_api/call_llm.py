import requests
import urllib3
import json
import logging
from lib.exception_handling import StandardException
from .config.constants import (REQUEST,
                               RESPONSE,
                               SUCCESS,
                               INVALID_RESPONSE_FORMAT,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               STANDARD_EXCEPTION,
                               UNHANDLED_EXCEPTION)
from .config.internal_journey_config import (ENABLE_API_LOGGING,
                                             BYPASS_LLM_API,
                                             LLM_API_ENDPOINT,
                                             LLM_API_TIMEOUT
                                             )
from .config.journey_config import VERIFY_SSL
from .config.api_logger import coblogger
from .payload.llm_api_payload import llm_api_payload
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

LLM_API_NAME = 'LLM API'


@timeit
def call_llm(data: dict,
             tenant: str,
             internal_reference: str,
             external_reference: str,
             identity: dict,
             session_id=None) -> dict:
    if BYPASS_LLM_API:
        logger.debug(f"{LLM_API_NAME} bypassed")
        return {}
    else:
        url = LLM_API_ENDPOINT
        body, request_id, headers = llm_api_payload(data=data, identity=identity)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=LLM_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )
            logger.warning(f"Calling LLM API with timeout : {LLM_API_TIMEOUT}")
            log_payload = body.copy()
            if "base64_pdf" in log_payload and log_payload["base64_pdf"]:
                log_payload["base64_pdf"] = (
                    log_payload["base64_pdf"][:50] + "...(truncated)..."
                    if len(log_payload["base64_pdf"]) > 50
                    else log_payload["base64_pdf"]
                )
            logger.info("LLM Prepared payload: %s", log_payload)
            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=headers,
                                     verify=VERIFY_SSL,
                                     timeout=LLM_API_TIMEOUT)
            logger.warning(f"Response from LLM is : {response.text}")

            if response.status_code == 200 or response.status_code == 201:
                result = json.loads(response.text)
                if result:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            tenant=tenant,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=LLM_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.content,
                            endpoint=url,
                            exception=None,
                        )
                    return {"status": SUCCESS, "details": result}
                else:
                    logger.debug("failed....")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            tenant=tenant,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=LLM_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.content,
                            endpoint=url,
                            exception=INVALID_RESPONSE_FORMAT,
                        )
                    return {"status": ERROR, "message": INVALID_RESPONSE_FORMAT}
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        request_id=request_id,
                        tenant=tenant,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=LLM_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.content,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError:
            logger.exception(f"VPN Connectivity Lost : {LLM_API_NAME}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=LLM_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": ERROR, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout:
            logger.exception(f"Request timed out :{LLM_API_NAME}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=LLM_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": ERROR, "message": TIMEOUT_ERROR}
        except StandardException as e:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=LLM_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception="Standard Exception:" + str(e),
                )
            logger.exception(f"Standard Exception : {LLM_API_NAME} : {str(e)}")
            return {"status": ERROR, "message": STANDARD_EXCEPTION}

        except Exception as e:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=LLM_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception="Unhandled Exception:" + str(e),
                )
            logger.exception(f"Unhandled Exception : {LLM_API_NAME} : {str(e)}")
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
