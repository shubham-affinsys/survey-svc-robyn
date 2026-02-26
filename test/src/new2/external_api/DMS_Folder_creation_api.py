import json
import logging

import requests
import urllib3

from .bypass_response.bypass_DMS_Folder_creation_api import SUCCESS_BYPASS_DMS_FOLDER_CREATION_API
from .config.api_logger import coblogger
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST, STANDARD_EXCEPTION, SUCCESS, UNHANDLED_EXCEPTION
                               )
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    BYPASS_DMS_FOLDER_CREATION_API,
                                    DMS_FOLDER_CREATION_TIMEOUT, DMS_VERIFY_SSL, API_HEADERS_NUXEO, NUXEO_URL_2)
from .payload.DMS_Folder_creation_api_payload import dms_folder_creation_payload

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

DMS_FOLDER_CREATION_API_NAME = 'DMS Folder Creation API'


def folder_creation(data: dict, tenant: str, internal_reference, external_reference, session_id=None):
    if BYPASS_DMS_FOLDER_CREATION_API:
        logger.warning(f"{DMS_FOLDER_CREATION_API_NAME} bypassed")
        return SUCCESS_BYPASS_DMS_FOLDER_CREATION_API
    else:
        url = NUXEO_URL_2
        header = API_HEADERS_NUXEO
        body, request_id = dms_folder_creation_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FOLDER_CREATION_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {DMS_FOLDER_CREATION_API_NAME}")
            logger.info(f"DMS_FOLDER_CREATION_API = {external_reference}")
            logger.info(f"DMS_FOLDER_CREATION_API = {internal_reference}")
            logger.info(f"{DMS_FOLDER_CREATION_API_NAME} - URL : {url}")
            logger.info(f"{DMS_FOLDER_CREATION_API_NAME} - Headers : {header}")
            logger.info(f"{DMS_FOLDER_CREATION_API_NAME} - Request : {json.dumps(body)}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=header,
                                     verify=DMS_VERIFY_SSL,
                                     timeout=DMS_FOLDER_CREATION_TIMEOUT)

            logger.info(f"{DMS_FOLDER_CREATION_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{DMS_FOLDER_CREATION_API_NAME} Response: {response.text}")

            if response.status_code == 201:
                res = json.loads(response.text)
                # need to confirm this one -- success flag
                if res:
                    logger.info(f"Folder Created Successfully")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_FOLDER_CREATION_API_NAME,
                            stage=RESPONSE,
                            status=None,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )

                    return {
                        "status": SUCCESS,
                        "message": "Folder Created Successfully",
                    }
                else:
                    logger.info("Failed to create folder in DMS...")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_FOLDER_CREATION_API_NAME,
                            stage=RESPONSE,
                            status=None,
                            data=response.text,
                            endpoint=url,
                            exception=None,
                        )

                    return {
                        "status": ERROR,
                        "message": "Failed to create folder in DMS",
                    }
            else:
                logger.exception(f"Failed to create folder in DMS : API STATUS OTHER THAN 200")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=DMS_FOLDER_CREATION_API_NAME,
                        stage=RESPONSE,
                        status=None,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )

                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{DMS_FOLDER_CREATION_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FOLDER_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )

            return {"status": ERROR, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{DMS_FOLDER_CREATION_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FOLDER_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": ERROR, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{DMS_FOLDER_CREATION_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_FOLDER_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=UNHANDLED_EXCEPTION,
                )

            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
