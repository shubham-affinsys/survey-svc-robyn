import json
import logging
import requests
import urllib3
from .bypass_response.bypass_DMS_File_Upload_api import SUCCESS_BYPASS_DMS_FILE_UPLOAD_API
from .payload.DMS_File_Upload_api_payload import dms_file_upload_payload
from .config.journey_config import (BYPASS_DMS_FILE_UPLOAD_API,
                                    ENABLE_API_LOGGING,
                                    NUXEO_URL_1,
                                    DMS_FILE_UPLOAD_API_TIMEOUT,
                                    DMS_VERIFY_SSL)
from .config.constants import (SUCCESS,
                               RESPONSE,
                               ERROR,
                               TIMEOUT_ERROR,
                               REQUEST,
                               CONNECTION_ERROR,
                               API_STATUS_OTHER_THAN_200,
                               UNHANDLED_EXCEPTION
                               )
from .config.api_logger import coblogger
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

DMS_FILE_UPLOAD_API_NAME = 'DMS File Upload API'


@timeit
def file_upload(data: dict, tenant: str, internal_reference, external_reference, session_id=None):
    url = NUXEO_URL_1 + data["batchId"] + "/" + str(data["doc_number"])

    if BYPASS_DMS_FILE_UPLOAD_API:
        logger.warning(f"{DMS_FILE_UPLOAD_API_NAME} bypassed")
        return SUCCESS_BYPASS_DMS_FILE_UPLOAD_API
    else:
        body, request_id, header, files = dms_file_upload_payload(data=data)
        try:

            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FILE_UPLOAD_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {DMS_FILE_UPLOAD_API_NAME}")
            logger.info(f"DMS_FILE_UPLOAD_API = {external_reference}")
            logger.info(f"DMS_FILE_UPLOAD_API = {internal_reference}")
            logger.info(f"{DMS_FILE_UPLOAD_API_NAME} - URL : {url}")
            logger.info(f"{DMS_FILE_UPLOAD_API_NAME} - Headers : {header}")
            logger.info(f"{DMS_FILE_UPLOAD_API_NAME} - Request : {body}")

            response = requests.request("POST",
                                        url,
                                        headers=header,
                                        timeout=DMS_FILE_UPLOAD_API_TIMEOUT,
                                        verify=DMS_VERIFY_SSL,
                                        data=body,
                                        files=files)

            logger.info(f"{DMS_FILE_UPLOAD_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{DMS_FILE_UPLOAD_API_NAME} Response: {response.text}")

            if response.status_code == 201:
                res = json.loads(
                    response.text.replace("<html>", "").replace("</html>", "")
                )
                if res:
                    logger.info("File Upload Successful...")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_FILE_UPLOAD_API_NAME,
                            stage=RESPONSE,
                            status=None,
                            data=body,
                            endpoint=url,
                            exception=None,
                        )

                    return {
                        "status": SUCCESS,
                        "file_name": data['file_name'],
                        "message": "File Upload Successful",
                    }
                else:
                    logger.exception("Failed to Upload Files...")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_FILE_UPLOAD_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=body,
                            endpoint=url,
                            exception="Failed to Upload File",
                        )

                    return {"status": ERROR,
                            "message": "Failed to Upload File"}
            else:
                logger.exception(f"Failed to Upload File to DMS : API STATUS OTHER THAN 200")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=DMS_FILE_UPLOAD_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=body,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError:
            logger.exception(f"{DMS_FILE_UPLOAD_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )

            return {"status": ERROR, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{DMS_FILE_UPLOAD_API_NAME} : Request Timeout....  : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": ERROR, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{DMS_FILE_UPLOAD_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FILE_UPLOAD_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
