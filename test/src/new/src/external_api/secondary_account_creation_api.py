import json
import logging
import requests
import urllib3
from lib.exception_handling import StandardException
from .bypass_response.bypass_secondary_account_creation_api import SUCCESS_BYPASS_SECONDARY_ACCOUNT_CREATION_API
from .payload.secondary_account_creation_api_payload import secondary_account_creation_payload
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               STANDARD_EXCEPTION,
                               SUCCESS,
                               API_HEADERS,
                               FAILED,
                               DATA_KEY_MISSING, ACCOUNT_CREATION_FAILED, MALFORMED_API_RESPONSE
                               )
from .config.api_logger import coblogger
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    BYPASS_SECONDARY_ACCOUNT_CREATION_API,
                                    SECONDARY_ACCOUNT_CREATION_ENDPOINT,
                                    SECONDARY_ACCOUNT_CREATION_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

SECONDARY_ACCOUNT_CREATION_API_NAME = 'Secondary Account Creation API'


@timeit
def create_secondary_account(data: dict, tenant: str, internal_reference: str, external_reference: str,
                             session_id=None):
    if BYPASS_SECONDARY_ACCOUNT_CREATION_API:
        logger.warning(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} bypassed")
        return SUCCESS_BYPASS_SECONDARY_ACCOUNT_CREATION_API
    else:
        url = SECONDARY_ACCOUNT_CREATION_ENDPOINT
        body, request_id = secondary_account_creation_payload(data=data)

        try:

            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {SECONDARY_ACCOUNT_CREATION_API_NAME}")
            logger.info(f"SECONDARY_ACC_CREATION_API = {external_reference}")
            logger.info(f"SECONDARY_ACC_CREATION_API = {internal_reference} - {request_id}")
            logger.info(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} - URL : {url}")
            logger.info(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=SECONDARY_ACCOUNT_CREATION_TIMEOUT)

            logger.info(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "data" in res:
                    if res["data"]["customerId"] != "" and res["data"]["accountId"] != "":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "CIF and Account Created Successfully",
                        }
                    elif res["data"]["customerId"] != "" and res["data"]["accountId"] == "":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=ACCOUNT_CREATION_FAILED,
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": ACCOUNT_CREATION_FAILED,
                        }
                    elif res["data"]["customerId"] == "" and res["data"]["accountId"] == "":

                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res["status"]["message"],
                            )

                        return {
                            "status": FAILED,
                            "details": res,
                            "message": res["status"]["message"],
                        }
                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=MALFORMED_API_RESPONSE,
                            )

                        return {
                            "status": FAILED,
                            "details": res,
                            "message": MALFORMED_API_RESPONSE,
                        }

                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=SECONDARY_ACCOUNT_CREATION_API_NAME,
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
                        api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )

            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{SECONDARY_ACCOUNT_CREATION_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=SECONDARY_ACCOUNT_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
