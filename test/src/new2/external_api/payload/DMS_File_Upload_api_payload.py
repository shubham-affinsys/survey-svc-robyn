import logging
import uuid
from lib.exception_handling import StandardException
from rest_framework import status
from ..config.journey_config import NUXEO_API_AUTHORIZATION_KEY

logger = logging.getLogger(__name__)


def dms_file_upload_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())
        payload = {}
        supported_image_extensions = ["png", "jpg", "jpeg"]
        supported_file_extensions = ["pdf", "rar", "zip"]
        file_extension = str(data["file_name"]).split(".")[-1]
        if file_extension in supported_image_extensions:
            file_type = "image"
        elif file_extension in supported_file_extensions:
            file_type = "application"
        else:
            file_type = "application"
        header = {
            "X-File-Name": data["file_name"],
            "X-File-Type": f"{file_type}/{str(file_extension)}",
            "X-Batch-No-Drop": "true",
            "Authorization": f"Basic {NUXEO_API_AUTHORIZATION_KEY}",
        }

        files = [
            ("File", (data['file_name'], data['file_obj'], f"{file_type}/+{str(file_extension)}"))
        ]

        return payload, request_id, header, files
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)


