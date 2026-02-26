import json
import uuid
import requests
import logging

from .config.api_logger import coblogger
from .config.constants import REQUEST, RESPONSE, FAILED, API_STATUS_OTHER_THAN_200, CONNECTION_ERROR, TIMEOUT_ERROR, \
    UNHANDLED_EXCEPTION, ERROR
from .config.journey_config import (BYPASS_DMS_DOCUMENT_CREATION_API,
                                    NUXEO_URL_2,
                                    API_HEADERS_NUXEO,
                                    DMS_DOCUMENT_CREATION_API_TIMEOUT,
                                    DMS_VERIFY_SSL, ENABLE_API_LOGGING
                                    )
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)

DMS_DOCUMENT_CREATE_API_NAME = 'DMS Create Document API'


@timeit
def create_document(folder_name, batch_id, file_name, doc_number, internal_reference, external_reference,
                    session_id=None, ):
    url = NUXEO_URL_2 + "/" + folder_name
    if BYPASS_DMS_DOCUMENT_CREATION_API:
        logger.warning(f"{DMS_DOCUMENT_CREATE_API_NAME} bypassed")
        return {"status": "success"}
    else:
        request_id = str(uuid.uuid4())[-10:]
        try:
            headers = API_HEADERS_NUXEO
            payload = (
                    '{\n "entity-type": "document",\n "name":"'
                    + file_name
                    + '",\n "type": "File",\n "properties" : {\n "dc:title":"'
                    + file_name
                    + '",\n "file:content": {\n "upload-batch":"'
                    + batch_id
                    + '",\n "upload-fileId":"'
                    + str(doc_number)
                    + '"\n }\n }\n}'
            )
            logger.info(f"Calling API : {DMS_DOCUMENT_CREATE_API_NAME}")
            logger.info(f"DMS_DOCUMENT_CREATION_API = {external_reference}")
            logger.info(f"DMS_DOCUMENT_CREATION_API = {internal_reference}")
            logger.info(f"{DMS_DOCUMENT_CREATE_API_NAME} - URL : {url}")
            logger.info(f"{DMS_DOCUMENT_CREATE_API_NAME} - Payload : {payload}")

            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_DOCUMENT_CREATE_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=payload,
                    endpoint=url,
                    exception=None,
                )

            response = requests.request("POST", url,
                                        headers=headers,
                                        timeout=DMS_DOCUMENT_CREATION_API_TIMEOUT,
                                        verify=DMS_VERIFY_SSL,
                                        data=payload)

            logger.info(f"{DMS_DOCUMENT_CREATE_API_NAME} Status Code : {str(response.status_code)}")
            logger.info(f"{DMS_DOCUMENT_CREATE_API_NAME} Response : {response.text}")

            if response.status_code == 201:
                res = json.loads(
                    response.text.replace("<html>", "").replace("</html>", "")
                )
                if res:
                    logger.info("Document Created Successfully")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_DOCUMENT_CREATE_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )

                    return {
                        "status": "success",
                        "message": "Document Created Successfully",
                    }
                else:
                    logger.exception("validation failed...")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_DOCUMENT_CREATE_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception="Failed to Create Document",
                        )
                    return {"status": FAILED, "message": "Failed to Create Document"}
            else:
                logger.exception(f"Failed to create folder in DMS : API STATUS OTHER THAN 200")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api="DMS Create Document API",
                        stage="Response",
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )

                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{DMS_DOCUMENT_CREATE_API_NAME}: VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_DOCUMENT_CREATE_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )

            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{DMS_DOCUMENT_CREATE_API_NAME}: Request timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_DOCUMENT_CREATE_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )

            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{DMS_DOCUMENT_CREATE_API_NAME} : Exception Found :{e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_DOCUMENT_CREATE_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception="Unhandled Exception : " + str(e)[:150],
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
