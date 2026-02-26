import time
import functools
import logging
logger = logging.getLogger(__name__)


import base64

def convert_minio_to_base64(minio_link):
    logger.info("converting minio to base 64")
    try:
        minio_link_base64 = base64.b64encode(minio_link.encode()).decode()
        logger.info("!!!!!!Successfully converted!!!!!")
        return minio_link_base64
    except Exception as e:
        logger.info(f"Converting to base64 failed due to {e}")
