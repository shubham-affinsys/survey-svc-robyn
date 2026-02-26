import json
import logging
import requests
import urllib3
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from .bypass_response.bypass_sms_utility_api import SUCCESS_BYPASS_SMS_UTILITY_API
from .payload.sms_utility_api_payload import sms_utility_payload
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               STANDARD_EXCEPTION,
                               SUCCESS, FAILED, API_HEADERS
                               )
from .config.api_logger import coblogger
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    SMS_UTILITY_ENDPOINT,
                                    SMS_UTILITY_TIMEOUT,
                                    BYPASS_SMS_UTILITY_API,
                                    SMS_MAX_RETRY)

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

SMS_UTILITY_API_NAME = 'SMS API'


def get_retry_session(retries, session=None, backoff_factor=0.3):
    session = session or requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        method_whitelist=False,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


def send_sms(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_SMS_UTILITY_API:
        logger.warning(f"{SMS_UTILITY_API_NAME} bypassed")
        return SUCCESS_BYPASS_SMS_UTILITY_API
    else:
        url = SMS_UTILITY_ENDPOINT
        body, request_id = sms_utility_payload(data=data)

        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SMS_UTILITY_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {SMS_UTILITY_API_NAME}")
            logger.info(f"SMS_API = {external_reference}")
            logger.info(f"SMS_API = {internal_reference} - {request_id}")
            logger.info(f"{SMS_UTILITY_API_NAME} - URL : {url}")
            logger.info(f"{SMS_UTILITY_API_NAME} - Request : {body}")

            # requests_session = get_retry_session(retries=SMS_MAX_RETRY)

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     timeout=SMS_UTILITY_TIMEOUT)

            logger.info(f"{SMS_UTILITY_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{SMS_UTILITY_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if res["code"]=="success":
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=SMS_UTILITY_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )
                    return {"status": SUCCESS,
                            "message": "SMS Sent Successfully"}

                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=SMS_UTILITY_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=UNHANDLED_EXCEPTION,
                        )
                    return {"status": FAILED, "message": UNHANDLED_EXCEPTION}

            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=SMS_UTILITY_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{FAILED} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SMS_UTILITY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{SMS_UTILITY_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SMS_UTILITY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{SMS_UTILITY_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SMS_UTILITY_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=None,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
