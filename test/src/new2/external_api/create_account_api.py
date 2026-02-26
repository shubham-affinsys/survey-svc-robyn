import json
import logging
import requests
import urllib3
from .bypass_response.bypass_create_account import SUCCESS_BYPASS_CREATE_ACCOUNT_API
from .payload.create_account_payload import create_account_payload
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
    ENABLE_API_LOGGING,
    BYPASS_CREATE_ACCOUNT_API,
    CREATE_ACCOUNT_ENDPOINT,
    CREATE_ACCOUNT_TIMEOUT
    )
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

CREATE_ACCOUNT_API_NAME = 'Create account API'


@timeit
def create_account_api(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_CREATE_ACCOUNT_API:
        logger.warning(f"{CREATE_ACCOUNT_API_NAME} bypassed")
        return SUCCESS_BYPASS_CREATE_ACCOUNT_API
    else:
        url = CREATE_ACCOUNT_ENDPOINT
        body, request_id = create_account_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_ACCOUNT_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {CREATE_ACCOUNT_API_NAME}")
            logger.info(f"Create account  = {external_reference}")
            logger.info(f"create account  = {internal_reference} - {request_id}")
            logger.info(f"{CREATE_ACCOUNT_API_NAME} - URL : {url}")
            logger.info(f"{CREATE_ACCOUNT_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     timeout=CREATE_ACCOUNT_TIMEOUT)

            logger.info(f"{CREATE_ACCOUNT_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{CREATE_ACCOUNT_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "responseMessage" in res:
                    if res["responseMessage"] == "success":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_ACCOUNT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "Account created successfully",
                        }
                    
                    elif res["responseMessage"]=="PROFITS®_-_THE_REFERENCE_SENT_BY_THE_EXTERNAL_CHANNEL_IS_NOT_UNIQUE":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_ACCOUNT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=STANDARD_EXCEPTION,
                            )
                        return {"status": FAILED, "message": "reference sent by the external channel is not unique"}
                    
                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_ACCOUNT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=STANDARD_EXCEPTION,
                            )
                        return {"status": FAILED, "message": res.get("responseMessage","unhandled payload response received.")}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=CREATE_ACCOUNT_API_NAME,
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
                        api=CREATE_ACCOUNT_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{CREATE_ACCOUNT_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_ACCOUNT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{CREATE_ACCOUNT_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_ACCOUNT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{CREATE_ACCOUNT_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_ACCOUNT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
