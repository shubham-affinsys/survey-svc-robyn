import json
import uuid
import requests
import logging
import urllib3
from .config.api_logger import coblogger
from .config.constants import (UNHANDLED_EXCEPTION,
                               ERROR, FAILED,
                               TIMEOUT_ERROR,
                               CONNECTION_ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST)
from .config.journey_config import (NUXEO_URL_1,
                                    ENABLE_API_LOGGING,
                                    BYPASS_DMS_BATCH_CREATION_API,
                                    API_HEADERS_NUXEO,
                                    DMS_BATCH_CREATION_API_TIMEOUT,
                                    DMS_VERIFY_SSL)
from .utils.time_utils import timeit

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

DMS_BATCH_CREATION_API_NAME = 'DMS Batch Creation API'


@timeit
def batch_creation(internal_reference, external_reference, session_id=None):
    if BYPASS_DMS_BATCH_CREATION_API:
        logger.warning(f"{DMS_BATCH_CREATION_API_NAME} bypassed")
        return {"status": "success"}
    else:
        request_id = internal_reference
        try:
            logger.info(f"Calling API : {DMS_BATCH_CREATION_API_NAME}")
            logger.info(f"DMS_BATCH_CREATION_API = {external_reference}")
            logger.info(f"DMS_BATCH_CREATION_API = {internal_reference}")
            logger.info(f"{DMS_BATCH_CREATION_API_NAME} - URL : {NUXEO_URL_1}")

            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_BATCH_CREATION_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=None,
                    endpoint=NUXEO_URL_1,
                    exception=None,
                    session_id=session_id,

                )

            response = requests.post(
                NUXEO_URL_1,
                headers=API_HEADERS_NUXEO,
                timeout=DMS_BATCH_CREATION_API_TIMEOUT,
                verify=DMS_VERIFY_SSL,
            )

            logger.info(f"{DMS_BATCH_CREATION_API_NAME} Status Code : {str(response.status_code)}")
            logger.info(f"{DMS_BATCH_CREATION_API_NAME} Response : {response.text}")

            if response.status_code == 201:
                res = json.loads(response.text)
                if res["batchId"]:
                    logger.info(f"Created batch successfully and Batch ID is {res['batchId']}")
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_BATCH_CREATION_API_NAME,
                            stage="Response",
                            status=response.status_code,
                            data=response.text,
                            endpoint=NUXEO_URL_1,
                            exception=None,
                            session_id=session_id,
                        )
                    return {
                        "status": "success",
                        "batch_id": res["batchId"],
                        "message": "BatchId Created Successfully",
                    }
                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            request_id=request_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=DMS_BATCH_CREATION_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=NUXEO_URL_1,
                            exception="Failed to create Batch",
                            session_id=session_id,
                        )
                    return {"status": FAILED, "message": "Failed to create Batch"}
            else:
                logger.info(f"Failed to create folder in DMS : API STATUS OTHER THAN 200")
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        request_id=request_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=DMS_BATCH_CREATION_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=NUXEO_URL_1,
                        exception=API_STATUS_OTHER_THAN_200,
                        session_id=session_id,
                    )
                return {"status": FAILED, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{DMS_BATCH_CREATION_API_NAME}: VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_BATCH_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=NUXEO_URL_1,
                    exception=CONNECTION_ERROR,
                    session_id=session_id,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{DMS_BATCH_CREATION_API_NAME}: Request time out....  : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_BATCH_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=NUXEO_URL_1,
                    exception=TIMEOUT_ERROR,
                    session_id=session_id,
                )
            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{DMS_BATCH_CREATION_API_NAME}: Exception Found :{e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    request_id=request_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=DMS_BATCH_CREATION_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=NUXEO_URL_1,
                    session_id=session_id,
                    exception="Unhandled Exception : " + str(e)[:150],
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
