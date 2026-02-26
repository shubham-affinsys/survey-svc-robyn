import json
import logging
import requests
import urllib3
from lib.exception_handling import StandardException
from .config.api_logger import coblogger
from .config.constants import API_HEADERS, FAILED, INVALID_RESPONSE_FORMAT, DATA_KEY_MISSING
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    BYPASS_TPIN_CHECK_API,
                                    TPIN_CHECK_ENDPOINT,
                                    TPIN_CHECK_TIMEOUT)
from ..external_api.bypass_response.bypass_tpin_check_api import SUCCESS_BYPASS_TPIN_CHECK_API
from ..external_api.payload.tpin_check_api_payload import tpin_check_payload
from ..onboarding_extension.config.core_config import (CONNECTION_ERROR,
                                                       TIMEOUT_ERROR,
                                                       UNHANDLED_EXCEPTION,
                                                       ERROR,
                                                       API_STATUS_OTHER_THAN_200,
                                                       RESPONSE,
                                                       REQUEST,
                                                       STANDARD_EXCEPTION,
                                                       SUCCESS
                                                       )

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

TPIN_CHECK_API_NAME = 'Validate TPIN API'


def validate_id(tenant: str,
                data: dict,
                internal_reference: str,
                external_reference: str,
                session_id=None,
                ) -> dict:
    if BYPASS_TPIN_CHECK_API:
        logger.warning(f"{TPIN_CHECK_API_NAME} bypassed")
        return SUCCESS_BYPASS_TPIN_CHECK_API
    else:
        url = TPIN_CHECK_ENDPOINT
        body, request_id = tpin_check_payload(data=data)
    try:

        if ENABLE_API_LOGGING:
            coblogger.log_apis(
                tenant=tenant,
                request_id=request_id,
                session_id=session_id,
                internal_reference=internal_reference,
                external_reference=external_reference,
                api=TPIN_CHECK_API_NAME,
                stage=REQUEST,
                status=None,
                data=body,
                endpoint=url,
                exception=None,
            )

        logger.info(f"Calling API : {TPIN_CHECK_API_NAME}")
        logger.info(f"TPIN_CHECK_API = {external_reference}")
        logger.info(f"TPIN_CHECK_API = {internal_reference} - {request_id}")
        logger.info(f"{TPIN_CHECK_API_NAME} - URL : {url}")
        logger.info(f"{TPIN_CHECK_API_NAME} - Request : {body}")

        response = requests.post(url,
                                 data=json.dumps(body),
                                 headers=API_HEADERS,
                                 verify=VERIFY_SSL,
                                 timeout=TPIN_CHECK_TIMEOUT)

        logger.info(f"{TPIN_CHECK_API_NAME} Status Code : {response.status_code}")
        logger.info(f"Response object: {response}")
        logger.info(f"{TPIN_CHECK_API_NAME} Response :  {response.text}")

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
                            api=TPIN_CHECK_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )
                    return {
                        "status": SUCCESS,
                        "details": res,
                        "message": "TPIN check Successful",
                    }

                elif not res["status"]["isSuccess"]:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=TPIN_CHECK_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )
                    return {"status": FAILED, "message": res["status"]["message"]}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=internal_reference,
                            api=TPIN_CHECK_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=INVALID_RESPONSE_FORMAT,
                        )

                    return {"status": FAILED, "message": INVALID_RESPONSE_FORMAT}

            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=internal_reference,
                        api=TPIN_CHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=None,
                    )
                return {"status": FAILED, "message": DATA_KEY_MISSING}
        else:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=internal_reference,
                    api=TPIN_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=response.status_code,
                    data=response.text,
                    endpoint=url,
                    exception=API_STATUS_OTHER_THAN_200,
                )

            return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

    except requests.exceptions.ConnectionError as e:
        logger.exception(f"{TPIN_CHECK_API_NAME} : VPN Connectivity Lost.... : {e}")
        if ENABLE_API_LOGGING:
            coblogger.log_apis(
                tenant=tenant,
                request_id=request_id,
                session_id=session_id,
                internal_reference=internal_reference,
                external_reference=internal_reference,
                api=TPIN_CHECK_API_NAME,
                stage=RESPONSE,
                status=None,
                data=None,
                endpoint=url,
                exception=CONNECTION_ERROR,
            )

        return {"status": FAILED, "message": CONNECTION_ERROR}

    except requests.exceptions.Timeout as e:
        logger.exception(f"{TPIN_CHECK_API_NAME} : Request Timeout.... : {e}")
        if ENABLE_API_LOGGING:
            coblogger.log_apis(
                tenant=tenant,
                request_id=request_id,
                session_id=session_id,
                internal_reference=internal_reference,
                external_reference=internal_reference,
                api=TPIN_CHECK_API_NAME,
                stage=RESPONSE,
                status=None,
                data=None,
                endpoint=url,
                exception=TIMEOUT_ERROR,
            )

        return {"status": FAILED, "message": TIMEOUT_ERROR}

    except Exception as e:
        logger.exception(f"{TPIN_CHECK_API_NAME}: Exception is {e}")
        if ENABLE_API_LOGGING:
            coblogger.log_apis(
                tenant=tenant,
                request_id=request_id,
                session_id=session_id,
                internal_reference=internal_reference,
                external_reference=internal_reference,
                api=TPIN_CHECK_API_NAME,
                stage=RESPONSE,
                status=None,
                data=None,
                endpoint=url,
                exception=None,
            )
        return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
