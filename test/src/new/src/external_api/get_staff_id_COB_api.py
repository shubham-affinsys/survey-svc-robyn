import json
import logging
import requests
import urllib3
from .bypass_response.bypass_get_staff_id_api import SUCCESS_BYPASS_GET_STAFF_ID_API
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
                               INVALID_RESPONSE_FORMAT,
                               FAILED,
                               INVALID_API_STATUS
                               )
from .config.journey_config import (ENABLE_API_LOGGING,
                                    BYPASS_GET_STAFF_ID_API,
                                    GET_STAFF_ID_ENDPOINT,
                                    GET_STAFF_ID_TIMEOUT,
                                    VERIFY_SSL
                                    )
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()


def convert_staff_id_to_lov_format(res):
    num = 0
    data = res["data"]["records"]
    output = []
    for i in range(len(data)):
        item = data[i]
        result = {
            "id": num + 1,
            "major_key": "STAFF_ID",
            "minor_key": "##",
            "display_value": item["EmployeeName"],
            "api_value": item["EmployeeId"],
            "url": "",
            "default": "N",
        }
        num = num + 1
        output.append(result)
    return output


GET_STAFF_ID_API_NAME = 'Get Staff ID API'


@timeit
def get_staff_id(tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    if BYPASS_GET_STAFF_ID_API:
        logger.warning(f"{GET_STAFF_ID_API_NAME} bypassed")
        return SUCCESS_BYPASS_GET_STAFF_ID_API
    else:
        url = GET_STAFF_ID_ENDPOINT
        request_id = internal_reference

        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_STAFF_ID_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=None,
                )
            logger.info(f"Calling API : {GET_STAFF_ID_API_NAME}")
            logger.info(f"STAFF_ID_API = {external_reference}")
            logger.info(f"STAFF_ID_API = {internal_reference} - {request_id}")
            logger.info(f"{GET_STAFF_ID_API_NAME} - URL : {url}")

            response = requests.get(GET_STAFF_ID_ENDPOINT, verify=VERIFY_SSL, timeout=GET_STAFF_ID_TIMEOUT)

            logger.info(f"{GET_STAFF_ID_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{GET_STAFF_ID_API_NAME} Response :  {response.text}")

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
                                api=GET_STAFF_ID_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )
                        return {
                            "status": SUCCESS,
                            "details": res,
                            "message": "STAFF-ID Fetched Successfully",
                        }

                    elif not res["status"]["isSuccess"]:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=GET_STAFF_ID_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=None,
                            )

                        return {"status": FAILED, "message": INVALID_API_STATUS}

                    else:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=GET_STAFF_ID_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=INVALID_API_STATUS,
                            )

                        return {"status": FAILED, "message": INVALID_API_STATUS}
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=GET_STAFF_ID_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=INVALID_RESPONSE_FORMAT,
                        )

                    return {
                        "status": FAILED,
                        "message": INVALID_RESPONSE_FORMAT,
                    }

            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=GET_STAFF_ID_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{GET_STAFF_ID_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_STAFF_ID_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{GET_STAFF_ID_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_STAFF_ID_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{GET_STAFF_ID_API_NAME}: Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_STAFF_ID_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION + e,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
