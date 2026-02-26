import json
import logging
import requests
import urllib3
from .bypass_response.bypass_create_agreement_api import SUCCESS_BYPASS_CREATE_AGREEMENT_API
from .payload.create_agreement_payload import create_agreement_payload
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
    BYPASS_CREATE_AGREEMENT_API,
    CREATE_AGREEMENT_TIMEOUT,
    CREATE_AGREEMENT_ENDPOINT
)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

CREATE_AGREEMENT_API_NAME = 'Create Agreement API'


@timeit
def create_agreement(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_CREATE_AGREEMENT_API:
        logger.warning(f"{CREATE_AGREEMENT_API_NAME} bypassed")
        return SUCCESS_BYPASS_CREATE_AGREEMENT_API
    else:
        url = CREATE_AGREEMENT_ENDPOINT
        body, request_id = create_agreement_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_AGREEMENT_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {CREATE_AGREEMENT_API_NAME}")
            logger.info(f"Create Agreement API = {external_reference}")
            logger.info(f"Create Agreement API = {internal_reference} - {request_id}")
            logger.info(f"{CREATE_AGREEMENT_API_NAME} - URL : {url}")
            logger.info(f"{CREATE_AGREEMENT_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=CREATE_AGREEMENT_TIMEOUT)

            logger.info(f"{CREATE_AGREEMENT_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{CREATE_AGREEMENT_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "responseType" in res:
                    if res["responseType"] == SUCCESS:
                        logger.info(f"create agreement ------- success")
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_AGREEMENT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "Create Agreement Successful",
                        }
                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_AGREEMENT_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res.get("message"),
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": "Create Agreement Failure",
                        }
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CREATE_AGREEMENT_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{CREATE_AGREEMENT_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{CREATE_AGREEMENT_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{CREATE_AGREEMENT_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_AGREEMENT_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
