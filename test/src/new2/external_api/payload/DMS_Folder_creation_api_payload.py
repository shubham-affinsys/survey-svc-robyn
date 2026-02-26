import logging
import uuid

from lib.exception_handling import StandardException
from rest_framework import status

from ..config.journey_config import API_HEADERS_NUXEO

logger = logging.getLogger(__name__)


def dms_folder_creation_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())
        payload = {
                "entity-type": "document",
                "name": data["folder_name"],
                "type": "Folder",
                "properties": {"dc:title": data["folder_name"]},
            }
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
