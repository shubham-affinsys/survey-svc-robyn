import logging
import uuid
from datetime import datetime
import pytz
import uuid
import base64
from django.conf import settings
from lib.exception_handling import StandardException
from ..config.journey_config import TIME_STAMP, CHANNEL_ID
from rest_framework import status
from ...wrappers.onboarding.client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
from ..utils.password_token import password_generator
from s3client.s3lib import S3Client
client = S3Client()

logger = logging.getLogger(__name__)


def profits_file_upload_payload(data: dict) -> tuple:
    if isinstance(data, dict) and data:
        logger.info(f"the data is ------------ {data}")
        file_data = data.get("file_data",{}).get("obj_path","")
        # base64_blob = base64.b64encode(file_data.encode()).decode() if file_data else ""
        base64 = client.get_b64_from_object_path(
                bucket_name=settings.BUCKET_NAME,
                object_path=file_data
            )   
        base64_string = base64.decode('utf-8')
        request_id = str(uuid.uuid4())[:10]
        password, timestamp = password_generator()
        payload = {
            "channelId": CHANNEL_ID,
            "password": password,
            "timestamp": timestamp,
            "messageId": uuid.uuid4().hex[:10],
            "filename": "document.pdf",
            "fileCategory": 1,
            "fileDescription": "This is a  document",
            "fileComments": "Reviewed and approved.",
            "blob": base64_string,
            "cusId": data.get('custId')
        }
        logger.info(f"This is the generated payload ---- {payload}")
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)


