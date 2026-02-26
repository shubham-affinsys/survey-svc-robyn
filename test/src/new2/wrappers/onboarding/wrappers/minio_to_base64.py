import logging
import os
import uuid
from s3client.s3lib import S3Client
from django.conf import settings
from ...config.core_config import CONTENT_TYPE_MAPPING
from ...generic.get_base_64_from_file import get_base64_from_file
from ...generic.remove_downloaded_file import remove_file_if_exists
from ...services.misc.reduce_file_size import reduce_file_size

logger = logging.getLogger(__name__)
client = S3Client()


def convert_minio_to_base64(path):
    # Extract obj path from Minio Link
    external_url = path.split('?')[0]
    internal_url = external_url.replace(f"{settings.S3_EXTERNAL_HOST_URL}", f"{settings.S3_INTERNAL_HOST_URL}")
    object_path = internal_url.split(f"{settings.BUCKET_NAME}/")[-1]
    file_extension = object_path.split(".")[-1]
    temp_file_name = f"signature_{str(uuid.uuid4())}.{file_extension}"

    # Extract Base64 from Minio
    try:
        file_download_status = client.download_file(bucket_name=settings.BUCKET_NAME,
                                                    object_path=object_path,
                                                    file_path=temp_file_name)
        logger.info(f"signature file download status : {file_download_status}")
        file_conversion_res = reduce_file_size(input_image_path=temp_file_name,
                                               target_size_kb=13,
                                               output_image_path=temp_file_name)
        logger.info(f"File Conversion Response : {file_conversion_res}")
        file_size_after = os.path.getsize(temp_file_name) / 1024 / 1024
        logger.info(f"Image : {object_path} reduced with file name : {temp_file_name}, Size After  : {file_size_after}")
        base_64_string = get_base64_from_file(file_path=temp_file_name)
        remove_file_if_exists(temp_file_name)
        return base_64_string
    except Exception as e:
        logger.exception(f"Converting to base64 failed due to {e}")
        remove_file_if_exists(temp_file_name)
        return ""


def convert_minio_to_bas64_with_content_type(path):
    external_url = path.split('?')[0]
    internal_url = external_url.replace(f"{settings.S3_EXTERNAL_HOST_URL}", f"{settings.S3_INTERNAL_HOST_URL}")
    object_path = internal_url.split(f"{settings.BUCKET_NAME}/")[-1]
    file_name = object_path.split("/")[-1]
    file_extension = file_name.split(".")[-1]
    content_type = CONTENT_TYPE_MAPPING[file_extension.lower()]
    b64_data = "data:" + content_type + ";" + "base64," + str(
        client.get_b64_from_object_path(bucket_name=settings.BUCKET_NAME,
                                        object_path=object_path).decode('utf-8')
    )
    return b64_data
