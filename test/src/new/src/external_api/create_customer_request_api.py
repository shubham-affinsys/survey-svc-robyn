import json
import logging
import requests
import urllib3
from .bypass_response.bypass_create_customer_request import SUCCESS_BYPASS_CREATE_CUSTOMER_REQUEST
from .payload.create_customer_request_payload import create_customer_request_payload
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
    BYPASS_CREATE_CUSTOMER_REQUEST,
    CREATE_CUSTOMER_REQUEST_ENDPOINT,
    CREATE_CUSTOMER_REQUEST_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

CREATE_CUSTOMER_REQUEST_API_NAME = 'Create Customer Request API'


@timeit
def create_customer_request(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_CREATE_CUSTOMER_REQUEST:
        logger.warning(f"{CREATE_CUSTOMER_REQUEST_API_NAME} bypassed")
        return SUCCESS_BYPASS_CREATE_CUSTOMER_REQUEST
    else:
        url = CREATE_CUSTOMER_REQUEST_ENDPOINT
        body, request_id = create_customer_request_payload(data=data)
        try:
            # Log API request if enabled
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_CUSTOMER_REQUEST_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {CREATE_CUSTOMER_REQUEST_API_NAME}")
            response = requests.post(
                url,
                data=json.dumps(body),
                headers=API_HEADERS,
                verify=VERIFY_SSL,
                timeout=CREATE_CUSTOMER_REQUEST_TIMEOUT
            )

            # logger.info(f"{CREATE_CUSTOMER_REQUEST_API_NAME} Status Code : {response.status}")
            logger.info(f"{CREATE_CUSTOMER_REQUEST_API_NAME} Response :  {response.text}")

            res = json.loads(response.text)
            logger.info(f"the res is --------{res}")
            if res.get("status") == "Success":
                logger.info(f"Create Customer Request Successful: {res}")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CREATE_CUSTOMER_REQUEST_API_NAME,
                        stage=RESPONSE,
                        status=SUCCESS,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {
                    "status": SUCCESS,
                    "details": res,
                    "message": "Create Customer Request Successful",
                }
            elif res.get("message") == "PROFITS®_-_THE_REFERENCE_SENT_BY_THE_EXTERNAL_CHANNEL_IS_NOT_UNIQUE":
                logger.error(f"Duplicate message ID: {res}")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CREATE_CUSTOMER_REQUEST_API_NAME,
                        stage=RESPONSE,
                        status=FAILED,
                        data=response.text,
                        endpoint=url,
                        exception="Duplicate message ID",
                    )
                return {
                    "status": FAILED,
                    "details": res,
                    "message": "Duplicate message ID",
                }
            elif res.get("message") == "TAX_ID_BELONGS_TO_ANOTHER_CUSTOMER":
                logger.error(f"Existing customer details in payload: {res}")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CREATE_CUSTOMER_REQUEST_API_NAME,
                        stage=RESPONSE,
                        status=FAILED,
                        data=response.text,
                        endpoint=url,
                        exception="existing user",
                    )
                return {
                    "status": FAILED,
                    "details": res,
                    "message": "Existing user",
                }
            else:
                logger.error(f"Unhandled response: {res}")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=CREATE_CUSTOMER_REQUEST_API_NAME,
                        stage=RESPONSE,
                        status=FAILED,
                        data=response.text,
                        endpoint=url,
                        exception=MALFORMED_API_RESPONSE,
                    )
                return {
                    "status": FAILED,
                    "message": MALFORMED_API_RESPONSE,
                    "details": res
                }

        except requests.exceptions.Timeout as e:
            logger.exception(f"{CREATE_CUSTOMER_REQUEST_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_CUSTOMER_REQUEST_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}
        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{CREATE_CUSTOMER_REQUEST_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_CUSTOMER_REQUEST_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except Exception as e:
            logger.exception(f"{CREATE_CUSTOMER_REQUEST_API_NAME} : Exception occurred: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_CUSTOMER_REQUEST_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": "Unhandled exception occurred"}
