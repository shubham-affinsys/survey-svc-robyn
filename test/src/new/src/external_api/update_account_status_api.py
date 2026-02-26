import json
import logging
import requests
import urllib3
from .bypass_response.bypass_update_account_status import SUCCESS_UPDATE_ACCOUNT_STATUS_API
from .payload.update_account_status_payload import update_account_status_payload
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
    UPDATE_ACCOUNT_STATUS_ENDPOINT,
    UPDATE_ACCOUNT_STATUS_TIMEOUT,
    BYPASS_UPDATE_ACCOUNT_STATUS_API)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

UPDATE_ACCOUNT_STATUS_API_NAME = 'Update Account Status API'


@timeit
def update_account_status(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_UPDATE_ACCOUNT_STATUS_API:
        logger.warning(f"{UPDATE_ACCOUNT_STATUS_API_NAME} bypassed")
        return SUCCESS_UPDATE_ACCOUNT_STATUS_API
    else:
        url = UPDATE_ACCOUNT_STATUS_ENDPOINT
        body, request_id = update_account_status_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {UPDATE_ACCOUNT_STATUS_API_NAME}")
            logger.info(f"UPDATE_ACCOUNT_STATUS_API = {external_reference}")
            logger.info(f"UPDATE_ACCOUNT_STATUS_API = {internal_reference} - {request_id}")
            logger.info(f"{UPDATE_ACCOUNT_STATUS_API_NAME} - URL : {url}")
            logger.info(f"{UPDATE_ACCOUNT_STATUS_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     timeout=UPDATE_ACCOUNT_STATUS_TIMEOUT)

            logger.info(f"{UPDATE_ACCOUNT_STATUS_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{UPDATE_ACCOUNT_STATUS_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "responseType" in res:
                    if res["responseType"]== SUCCESS:
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=None,
                                )
                            return {
                                "status": SUCCESS,
                                "details": res,
                                "message": "Account status updated Successfully",
                            }
                    elif res["responseType"]== ERROR:
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=res.get("responseMessage"),
                                )
                            return {
                                "status": FAILED,
                                "details": res,
                                "message": res.get("responseMessage", "Update Account Status API Failure"),
                            }
                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=UPDATE_ACCOUNT_STATUS_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=STANDARD_EXCEPTION,
                            )
                        return {"status": FAILED, "message": STANDARD_EXCEPTION}

                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=UPDATE_ACCOUNT_STATUS_API_NAME,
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
                        api=UPDATE_ACCOUNT_STATUS_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{UPDATE_ACCOUNT_STATUS_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{UPDATE_ACCOUNT_STATUS_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{UPDATE_ACCOUNT_STATUS_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=UPDATE_ACCOUNT_STATUS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
