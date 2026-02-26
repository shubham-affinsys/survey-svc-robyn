import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.profits_file_upload_api import profits_file_upload

logger = logging.getLogger(__name__)


def profits_file_upload_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    try:
        res = profits_file_upload(
            data=data,
            internal_reference=internal_reference,
            external_reference=external_reference,
            tenant=tenant,
            session_id=session_id
        )
        logger.info(f"Response from Profits File Upload: {res}")
        if res["status"] == SUCCESS:
            result = res.get("details", res)  
            logger.info(f"File upload succeeded. Result: {result}")
            return {
                "result": result,
                "status": SUCCESS,
                "message": "Profits file upload successful."
            }
        logger.error(f"Profits file upload failed with status: {res.get('status')}")
        return {
            "status": FAILED,
            "message": f"Profits file upload failed with status: {res.get('status')}"
        }
    except Exception as e:
        logger.error(f"An error occurred during the profits file upload: {e}")
        return {
            "status": FAILED,
            "message": f"An exception occurred: {str(e)}"
        }


