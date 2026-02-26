import json
import logging
import requests
import urllib3
from .bypass_response.bypass_stk_push_api import SUCCESS_STK_PUSH_API
from .payload.stk_push_payload import stk_push_payload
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
    BYPASS_STK_PUSH_API,
    STK_PUSH_ENDPOINT,
    STK_PUSH_TIMEOUT
    )
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

STK_PUSH_API_NAME = 'STK PUSH API'


@timeit
def stk_push_api(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_STK_PUSH_API:
        logger.warning(f"{STK_PUSH_API_NAME} bypassed")
        return SUCCESS_STK_PUSH_API
    else:
        url = STK_PUSH_ENDPOINT
        body, request_id = stk_push_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=STK_PUSH_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {STK_PUSH_API_NAME}")
            logger.info(f"STK PUSH API = {external_reference}")
            logger.info(f"STK PUSH API = {internal_reference} - {request_id}")
            logger.info(f"{STK_PUSH_API_NAME} - URL : {url}")
            logger.info(f"{STK_PUSH_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     timeout=STK_PUSH_TIMEOUT)

            logger.info(f"{STK_PUSH_TIMEOUT} Status Code : {response.status_code}")
            logger.info(f"{STK_PUSH_TIMEOUT} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "errorMessage" not in res:
                    if res["ResponseCode"]== "0":
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=STK_PUSH_TIMEOUT,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=None,
                                )
                            return {
                                "status": SUCCESS,
                                "details": res,
                                "message": res.get("CustomerMessage", "STK Push Success"),
                            }
                    else:
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=STK_PUSH_TIMEOUT,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=res.get("responseMessage"),
                                )
                            return {
                                "status": FAILED,
                                "details": res,
                                "message": "STK PUSH Response code other than 0",
                            }

                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=STK_PUSH_TIMEOUT,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=MALFORMED_API_RESPONSE,
                        )
                    return {"status": FAILED, "message": res.get("errorMessage", MALFORMED_API_RESPONSE)}


            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=STK_PUSH_TIMEOUT,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{STK_PUSH_TIMEOUT} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=STK_PUSH_TIMEOUT,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{STK_PUSH_TIMEOUT} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=STK_PUSH_TIMEOUT,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{STK_PUSH_TIMEOUT} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=STK_PUSH_TIMEOUT,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
