import json
import logging
import requests
import urllib3
from .bypass_response.bypassed_nid_lookup_api import SUCCESS_BYPASS_NTB_NID_LOOKUP_CHECK_API,SUCCESS_BYPASS_ETB_NID_LOOKUP_CHECK_API
from .payload.nid_lookup_api_payload import nid_lookup_payload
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
                               API_HEADERS, DATA_KEY_MISSING, MALFORMED_API_RESPONSE, FAILED,API_HEADERS_JSON
                               )
from .config.api_logger import coblogger
from .config.journey_config import (
    VERIFY_SSL,
    ENABLE_API_LOGGING,
    BYPASS_NID_LOOKUP_API,
    NID_LOOKUP_ENDPOINT,
    NID_LOOKUP_TIMEOUT
    )
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

NID_LOOKUP_API_NAME = 'NID LookUP API'


@timeit
def nid_lookup_check(data: dict, tenant: str, internal_reference, external_reference, session_id=None,customer_type=None) -> dict:
    if BYPASS_NID_LOOKUP_API:
        if customer_type == "ntb":
            logger.warning(f"{NID_LOOKUP_API_NAME} bypassed for NTB customer")
            return SUCCESS_BYPASS_NTB_NID_LOOKUP_CHECK_API
        elif customer_type == "etb":
            logger.warning(f"{NID_LOOKUP_API_NAME} bypassed for ETB customer")
            return SUCCESS_BYPASS_ETB_NID_LOOKUP_CHECK_API
        else:
            logger.error(f"{NID_LOOKUP_API_NAME} bypassed but unknown customer_type: {customer_type}")
            return {"status": "failed", "message": "Unknown customer_type for NID Lookup bypass", "details": {}}
    else:
        url = NID_LOOKUP_ENDPOINT
        body, request_id = nid_lookup_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=NID_LOOKUP_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {NID_LOOKUP_API_NAME}")
            logger.info(f"NID_LOOK_UP_API = {external_reference}")
            logger.info(f"NID_LOOK_UP_API = {internal_reference} - {request_id}")
            logger.info(f"{NID_LOOKUP_API_NAME} - URL : {url}")
            logger.info(f"{NID_LOOKUP_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body["data"]),
                                     headers=API_HEADERS_JSON,
                                     verify=VERIFY_SSL,
                                     timeout=NID_LOOKUP_TIMEOUT)

            logger.info(f"{NID_LOOKUP_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{NID_LOOKUP_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=NID_LOOKUP_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {
                    "status": SUCCESS,
                    "message": "NID Lookup API Success & Customer Found",
                    "details": res,
                }


            elif response.status_code == 404:
                res = json.loads(response.text)
                if "code" in res and res["code"] == 404:
                    logger.error(f"{NID_LOOKUP_API_NAME} : Customer not found")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=NID_LOOKUP_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception="Customer not found",
                        )
                    return {"status": FAILED, "message": "Customer Details Not Found"}
                else:
                    logger.error(f"{NID_LOOKUP_API_NAME} : API Response status is 404 but code in response payload is not 404")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=NID_LOOKUP_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=API_STATUS_OTHER_THAN_200,
                        )
                    return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}
            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=NID_LOOKUP_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{NID_LOOKUP_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=NID_LOOKUP_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR, "details": {}, }

        except requests.exceptions.Timeout as e:
            logger.exception(f"{NID_LOOKUP_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=NID_LOOKUP_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR, "details": {}, }

        except Exception as e:
            logger.exception(f"{NID_LOOKUP_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=NID_LOOKUP_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION, "details": {}, }
