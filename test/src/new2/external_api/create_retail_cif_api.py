import json
import logging
import requests
import urllib3
from .bypass_response.bypass_create_retail_cif_api import SUCCESS_BYPASS_CREATE_RETAIL_CIF_API
from .config.api_logger import coblogger
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               STANDARD_EXCEPTION,
                               SUCCESS,
                               FAILED,
                               API_HEADERS,
                               DATA_KEY_MISSING,
                               INVALID_API_STATUS, ACCOUNT_CREATION_FAILED, MALFORMED_API_RESPONSE
                               )
from .config.journey_config import (BYPASS_CREATE_RETAIL_CIF_API,
                                    CREATE_RETAIL_CIF_ENDPOINT,
                                    ENABLE_API_LOGGING,
                                    VERIFY_SSL,
                                    CREATE_RETAIL_CIF_TIMEOUT
                                    )
from .payload.create_retail_cif_api_payload import create_retail_cif_payload

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

CREATE_RETAIL_CIF_API_NAME = 'Create Retail CIF'


def create_retail_cif(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None):
    if BYPASS_CREATE_RETAIL_CIF_API:
        logger.warning(f"{CREATE_RETAIL_CIF_API_NAME} bypassed")
        return SUCCESS_BYPASS_CREATE_RETAIL_CIF_API
    else:
        logger.info("!!!!REACHED FINAL SUBMIT!!!!")
        url = CREATE_RETAIL_CIF_ENDPOINT
        body, request_id = create_retail_cif_payload(data=data)

        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_RETAIL_CIF_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )
            logger.info(f"Calling API : {CREATE_RETAIL_CIF_API_NAME}")
            logger.info(f"CREATE_RETAIL_CIF_API = {external_reference}")
            logger.info(f"CREATE_RETAIL_CIF_API = {internal_reference} - {request_id}")
            logger.info(f"{CREATE_RETAIL_CIF_API_NAME} - URL : {url}")
            logger.info(f"{CREATE_RETAIL_CIF_API_NAME} - Request : {json.dumps(body, indent=2)}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=CREATE_RETAIL_CIF_TIMEOUT)

            logger.info(f"{CREATE_RETAIL_CIF_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{CREATE_RETAIL_CIF_API_NAME} Response :  {response.text}")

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
                                api=CREATE_RETAIL_CIF_API_NAME,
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
                                api=CREATE_RETAIL_CIF_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=ACCOUNT_CREATION_FAILED,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "CIF Created Successfully",
                        }
                    elif res["data"]["customerId"] == "" and res["data"]["accountId"] == "":

                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=CREATE_RETAIL_CIF_API_NAME,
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
                                api=CREATE_RETAIL_CIF_API_NAME,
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
                            api=CREATE_RETAIL_CIF_API_NAME,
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
                        api=CREATE_RETAIL_CIF_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{CREATE_RETAIL_CIF_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_RETAIL_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{CREATE_RETAIL_CIF_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_RETAIL_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{CREATE_RETAIL_CIF_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=CREATE_RETAIL_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
