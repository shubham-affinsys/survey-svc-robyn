import json
import logging
import requests
import urllib3
from .config.api_logger import coblogger
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               SUCCESS,
                               FAILED,
                               API_HEADERS,
                               DATA_KEY_MISSING
                               )
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    FETCH_CUSTOMER_DETAILS_ENDPOINT,
                                    FETCH_CUSTOMER_DETAILS_TIMEOUT,
                                    BYPASS_FETCH_CUSTOMER_DETAILS_API)
from .bypass_response.bypass_fetch_customer_details_COB_api import SUCCESS_BYPASS_FETCH_CUSTOMER_DETAILS_API
from .payload.fetch_customer_details_COB_api_payload import fetch_customer_details_payload
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

FETCH_CUSTOMER_DETAILS_API_NAME = 'Fetch Customer Details API'


@timeit
def fetch_customer_details_from_cif(data: dict, tenant: str, internal_reference, external_reference,
                                    session_id=None) -> dict:
    if BYPASS_FETCH_CUSTOMER_DETAILS_API:
        logger.warning(f"{FETCH_CUSTOMER_DETAILS_API_NAME} bypassed")
        return SUCCESS_BYPASS_FETCH_CUSTOMER_DETAILS_API
    else:
        url = FETCH_CUSTOMER_DETAILS_ENDPOINT
        body, request_id = fetch_customer_details_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=FETCH_CUSTOMER_DETAILS_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {FETCH_CUSTOMER_DETAILS_API_NAME}")
            logger.info(f"FETCH_CUSTOMER_DETAILS_FROM_CIF_API = {external_reference}")
            logger.info(f"FETCH_CUSTOMER_DETAILS_FROM_CIF_API = {internal_reference} - {request_id}")
            logger.info(f"{FETCH_CUSTOMER_DETAILS_API_NAME} - URL : {url}")
            logger.info(f"{FETCH_CUSTOMER_DETAILS_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=FETCH_CUSTOMER_DETAILS_TIMEOUT)

            logger.info(f"{FETCH_CUSTOMER_DETAILS_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{FETCH_CUSTOMER_DETAILS_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "data" in res:
                    if res["status"]["isSuccess"]:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=FETCH_CUSTOMER_DETAILS_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )

                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "Customer Details Fetched Successfully",
                        }
                    elif not res["status"]["isSuccess"]:

                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=FETCH_CUSTOMER_DETAILS_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )

                        return {"status": ERROR,
                                "details": res,
                                "message": res["status"]["message"]}

                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=FETCH_CUSTOMER_DETAILS_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=UNHANDLED_EXCEPTION,
                            )
                        return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=FETCH_CUSTOMER_DETAILS_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=DATA_KEY_MISSING,
                        )

                    return {
                        "status": FAILED,
                        "message": DATA_KEY_MISSING,
                    }

            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=FETCH_CUSTOMER_DETAILS_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{FETCH_CUSTOMER_DETAILS_API_NAME} : VPN Connectivity Lost - {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=FETCH_CUSTOMER_DETAILS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{FETCH_CUSTOMER_DETAILS_API_NAME} : Request Timeout - {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=FETCH_CUSTOMER_DETAILS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{FETCH_CUSTOMER_DETAILS_API_NAME} : Exception - {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=FETCH_CUSTOMER_DETAILS_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
