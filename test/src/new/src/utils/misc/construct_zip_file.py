from rest_framework import status
from lib.exception_handling import StandardException
from s3client.s3lib import S3Client
from ...external_api.config.core_config import ZIP_BKP_BUCKET_NAME
from zipfile import ZipFile
from django.conf import settings
import os
import logging

boto_client = S3Client()
logger = logging.getLogger(__name__)

def get_zip_link(file_link_list: list, internal_reference: str):
    if internal_reference == "" or internal_reference is None:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
    
    for i in file_link_list:
        file_name = f"{i['internal_file_name_reference']}"
        obj_path = i['obj_path']
        bucket_name = i['bucket_name']
        boto_client.download_file(bucket_name=bucket_name, object_path=obj_path, file_path=file_name)

    zip_file = ZipFile(f"{internal_reference}.zip", "w")
    for i in file_link_list:
        file_name = f"{i['internal_file_name_reference']}"
        zip_file.write(file_name)
    zip_file.close()

    for i in file_link_list:
        file_name = f"{i['internal_file_name_reference']}"
        if os.path.exists(file_name):
            os.remove(file_name)
            logger.debug(f"The file {file_name} deleted Successfully")
        else:
            logger.debug(f"The file {file_name} does not exist")

    try:
        logger.info("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        file = f"{internal_reference}.zip"
        link = boto_client.upload_file_and_get_pre_signed_link(bucket_name=ZIP_BKP_BUCKET_NAME,
                                                               file_name=file,
                                                               object_path=f"zip_output/{file}",
                                                               expires_in=settings.DEFAULT_S3_LINK_EXPIRY_TIMEOUT,
                                                               content_type='application/zip')
        if os.path.exists(file):
            os.remove(file)
            logger.info(f"The Zip {file} deleted Successfully")
        else:
            logger.info(f"The zip {file} does not exist")

        return link
    
    except Exception as e:
        logger.exception(f" Exception Occurred  (get_zip_link) : Unhandled Exception : {e}")
        return None


