import json
import logging
import requests
import urllib3
from .bypass_response.bypass_retrieve_agreement_api import SUCCESS_BYPASS_RETRIEVE_AGREEMENT_API
from .payload.retrieve_agreement_payload import retrieve_agreement_payload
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
    BYPASS_RETRIEVE_AGREEMENT_API,
    RETRIEVE_AGREEMENT_TIMEOUT,
    RETRIEVE_AGREEMENT_ENDPOINT
)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

RETRIEVE_AGREEMENT_API_NAME = 'Retrieve Agreement API'


@timeit
def retrieve_agreement(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_RETRIEVE_AGREEMENT_API:
        logger.warning(f"{RETRIEVE_AGREEMENT_API_NAME} bypassed")
        return SUCCESS_BYPASS_RETRIEVE_AGREEMENT_API
    else:
        url = RETRIEVE_AGREEMENT_ENDPOINT
        body, request_id = retrieve_agreement_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=RETRIEVE_AGREEMENT_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {RETRIEVE_AGREEMENT_API_NAME}")
            logger.info(f"Retrieve Agreement API = {external_reference}")
            logger.info(f"Retrieve Agreement API = {internal_reference} - {request_id}")
            logger.info(f"{RETRIEVE_AGREEMENT_API_NAME} - URL : {url}")
            logger.info(f"{RETRIEVE_AGREEMENT_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=RETRIEVE_AGREEMENT_TIMEOUT)

            logger.info(f"{RETRIEVE_AGREEMENT_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{RETRIEVE_AGREEMENT_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "responseType" in res:
                    if res["responseType"] == SUCCESS:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=RETRIEVE_AGREEMENT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "Retrieve Agreement Successful",
                        }
                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=RETRIEVE_AGREEMENT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res.get("message"),
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": "Retrieve Agreement Failure",
                        }
                elif "responseMessage" in res:
                    if res["responseMessage"] == "PROFITS®_-_THE_REFERENCE_SENT_BY_THE_EXTERNAL_CHANNEL_IS_NOT_UNIQUE":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=RETRIEVE_AGREEMENT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": "Duplicate message ID",
                        }
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=RETRIEVE_AGREEMENT_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{RETRIEVE_AGREEMENT_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=RETRIEVE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{RETRIEVE_AGREEMENT_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=RETRIEVE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{RETRIEVE_AGREEMENT_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=RETRIEVE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
