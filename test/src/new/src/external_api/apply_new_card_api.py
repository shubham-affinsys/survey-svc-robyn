import json
import logging
import requests
import urllib3
from .bypass_response.bypass_apply_new_card_api import SUCCESS_BYPASS_APPLY_NEW_CARD_API
from .payload.apply_new_card_payload import apply_new_card_payload
from .config.api_logger import coblogger
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               INVALID_RESPONSE_FORMAT,
                               REQUEST, API_HEADERS, DATA_KEY_MISSING
                               )
from .config.journey_config import (
    VERIFY_SSL,
    ENABLE_API_LOGGING,
    BYPASS_APPLY_NEW_CARD_API,
    APPLY_NEW_CARD_ENDPOINT,
    APPLY_NEW_CARD_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

APPLY_NEW_CARD_API_NAME = 'Apply New Card'
from metadata.client import get_journey_conf

@timeit
def apply_new_card(data: dict, tenant: str, internal_reference, external_reference, session_id=None):
    if BYPASS_APPLY_NEW_CARD_API:
        logger.warning(f"{APPLY_NEW_CARD_API_NAME} bypassed")
        return SUCCESS_BYPASS_APPLY_NEW_CARD_API
    else:
        url = APPLY_NEW_CARD_ENDPOINT
        body, request_id = apply_new_card_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=APPLY_NEW_CARD_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )
            logger.info(f"Calling API : {APPLY_NEW_CARD_API_NAME}")
            logger.info(f"NEW_CARD_API = {external_reference}")
            logger.info(f"NEW_CARD_API = {internal_reference} - {request_id}")
            logger.info(f"{APPLY_NEW_CARD_API_NAME} - URL : {url}")
            logger.info(f"{APPLY_NEW_CARD_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=APPLY_NEW_CARD_TIMEOUT)

            logger.info(f"{APPLY_NEW_CARD_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{APPLY_NEW_CARD_API_NAME} Response : {response.text}")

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
                                api=APPLY_NEW_CARD_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )

                        return {
                            "status": "success",
                            "details": res["data"],
                            "message": res["data"]["responseMsg"],
                        }
                    elif not res["status"]["isSuccess"]:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=APPLY_NEW_CARD_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res["status"]["message"],
                            )

                        return {"status": ERROR, "message": res["status"]["message"]}

                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=APPLY_NEW_CARD_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=INVALID_RESPONSE_FORMAT,
                            )

                        return {"status": ERROR, "message": INVALID_RESPONSE_FORMAT}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=APPLY_NEW_CARD_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=DATA_KEY_MISSING,
                        )

                    return {
                        "status": ERROR,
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
                        api=APPLY_NEW_CARD_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,

                    )

                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}
        except requests.exceptions.ConnectionError:
            logger.exception(f"{APPLY_NEW_CARD_API_NAME} : VPN Connectivity Lost....")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=APPLY_NEW_CARD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": ERROR, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout:
            logger.exception(f"{APPLY_NEW_CARD_API_NAME} : Request Timeout.... ")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=APPLY_NEW_CARD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": ERROR, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{APPLY_NEW_CARD_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=APPLY_NEW_CARD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
