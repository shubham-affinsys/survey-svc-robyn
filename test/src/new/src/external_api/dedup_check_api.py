import json
import logging
import requests
import urllib3
from .bypass_response.bypass_dedup_check_api import SUCCESS_BYPASS_DEDUP_CHECK_API
from .payload.dedup_check_api_payload import dedup_check_payload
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
    BYPASS_DEDUP_CHECK_API,
    DEDUP_CHECK_ENDPOINT,
    DEDUP_CHECK_TIMEOUT)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

DEDUP_CHECK_API_NAME = 'Dedup Check API'


@timeit
def dedup_check(data: dict, tenant: str, internal_reference, external_reference, session_id=None,customer_type=None) -> dict:
    if BYPASS_DEDUP_CHECK_API:
        logger.warning(f"{DEDUP_CHECK_API_NAME} bypassed")
        return SUCCESS_BYPASS_DEDUP_CHECK_API
    else:
        url = DEDUP_CHECK_ENDPOINT
        body, request_id = dedup_check_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DEDUP_CHECK_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {DEDUP_CHECK_API_NAME}")
            logger.info(f"DEDUP_API = {external_reference}")
            logger.info(f"DEDUP_API = {internal_reference} - {request_id}")
            logger.info(f"{DEDUP_CHECK_API_NAME} - URL : {url}")
            logger.info(f"{DEDUP_CHECK_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body["data"]),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=DEDUP_CHECK_TIMEOUT)

            logger.info(f"{DEDUP_CHECK_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{DEDUP_CHECK_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "type" in res:
                    if res["type"] == SUCCESS:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=DEDUP_CHECK_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "DEDUP Check Successful",
                        }
                    elif res["type"] == "Unknown" and res[
                        "message"] == "MORE_THAN_ONE_CUSTOMER_FOUND_WITH_SAME_MOBILE_PHONE_NO":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=DEDUP_CHECK_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res.get("message"),
                            )
                        return {
                            "status": "MORE_THAN_ONE_CUSTOMER_FOUND_WITH_SAME_MOBILE_PHONE_NO",
                            "details": res,
                            "message": res.get("message", "Dedup Check Successful"),
                        }

                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=DEDUP_CHECK_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res.get("message"),
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": res.get("message", "Dedup Check Failure"),
                        }
                elif "responseType" in res:
                    if res["responseType"] == Timeout:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=DEDUP_CHECK_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=res.get("message"),
                            )
                        return {
                            "status": FAILED,
                            "details": res,
                            "message": res.get("responseMessage", "Dedup Check Failure"),
                        }

                        # elif not res["status"]["isSuccess"]:

                #         if ENABLE_API_LOGGING:
                #             coblogger.log_apis(
                #                 tenant=tenant,
                #                 request_id=request_id,
                #                 session_id=session_id,
                #                 internal_reference=internal_reference,
                #                 external_reference=external_reference,
                #                 api=DEDUP_CHECK_API_NAME,
                #                 stage=RESPONSE,
                #                 status=response.status_code,
                #                 data=response.text,
                #                 endpoint=url,
                #                 exception=res.get("status").get("message"),
                #             )
                #         return {
                #             "status": ERROR,
                #             "details": res,
                #             "message": res.get("status").get("message", "Dedup Check Failure"),
                #         }

                # else:
                #         if ENABLE_API_LOGGING:
                #             coblogger.log_apis(
                #                 tenant=tenant,
                #                 request_id=request_id,
                #                 session_id=session_id,
                #                 internal_reference=internal_reference,
                #                 external_reference=external_reference,
                #                 api=DEDUP_CHECK_API_NAME,
                #                 stage=RESPONSE,
                #                 status=response.status_code,
                #                 data=response.text,
                #                 endpoint=url,
                #                 exception=MALFORMED_API_RESPONSE,
                #             )
                #         return {"status": FAILED, "message": MALFORMED_API_RESPONSE}


            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=DEDUP_CHECK_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{DEDUP_CHECK_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DEDUP_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR, "details": {}, }

        except requests.exceptions.Timeout as e:
            logger.exception(f"{DEDUP_CHECK_API_NAME} : Request Timeout....: {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DEDUP_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR, "details": {}, }

        except Exception as e:
            logger.exception(f"{DEDUP_CHECK_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DEDUP_CHECK_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION, "details": {}, }
