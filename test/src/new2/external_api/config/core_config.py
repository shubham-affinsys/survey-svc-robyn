import os
from datetime import datetime
import pytz
from metadata.client import get_journey_conf

SUCCESS = 'success'
FAILED = 'failed'
ERROR = 'error'
RESPONSE = 'Response'
REQUEST = 'Request'
CONNECTION_ERROR = 'Connection Error'
TIMEOUT_ERROR = 'Timeout Error'
UNHANDLED_EXCEPTION = 'Unhandled Exception'
STANDARD_EXCEPTION = 'Standard Exception'
API_STATUS_OTHER_THAN_200 = 'API Status Other than 200'
INVALID_RESPONSE_FORMAT = 'Invalid Response Format'
SOURCE_BRANCH = 'SOURCEBRANCH'

CONTENT_TYPE_MAPPING = {
    "jpeg": "image/jpeg",
    "jpg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "webp": "image/webp",
    "zip": "application/zip",
    "7z": "application/x-7z-compressed",
    "webm": "video/webm",
    "opus": "video/ogg",
    "ogv": "video/ogg",
    "mp4": "video/mp4",
    "x-matroska": "video/x-matroska",
    "mkv": "video/x-matroska",
    "m4a": "audio/mp4",
    "m3u8": "application/x-mpegURL"
}

ZIP_BKP_BUCKET_NAME = os.environ.get("BUCKET_NAME", "images")
TIME_STAMP = get_journey_conf(tenant='bbmaster', key="TIME_STAMP", default="UTC")
CURRENT_TENANT = 'bbmaster'
