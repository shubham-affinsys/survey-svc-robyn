from rest_framework import status
from lib.exception_handling import StandardException
from s3client.s3lib import S3Client
from ...external_api.config.constants import SUCCESS

from ..misc.construct_zip_file import get_zip_link
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication
from onboarding.helpers.v1.subapplication_utils import retrieve_subapplication_files_helper

import logging


boto_client = S3Client()
logger = logging.getLogger(__name__)


def download_file_zip(headers: dict, identity: dict, query_params: dict, body: dict):
    internal_reference = body.get('internal_reference')
    tenant = identity['tenant']
    logger.info(f"Internal Reference: {internal_reference} ------ Tenant: {tenant}")

    try:

        application_data = get_latest_version_subapplication(internal_reference=internal_reference, tenant=tenant)
        version_no = application_data.get('version_no')

        files_list = retrieve_subapplication_files_helper(internal_reference=internal_reference, tenant=tenant, version_no=version_no)

        if files_list:
            # logger.debug(f"Zip Includes {files_list}")
            zip_link = get_zip_link(files_list, internal_reference)
            if zip_link:
                return {"status": SUCCESS, "result": {"path": zip_link}}
            else:
                logger.info(f"Zip Link Creation Failed")
                raise StandardException(code='ER-0019', status_code=status.HTTP_400_BAD_REQUEST)
    except ValueError as e:
        logger.exception(f" Exception Occurred (download_zip_wrapper_rt) : ValueError : {e}")
        raise StandardException(code='ER-0019', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f" Exception Occurred  (download_zip_wrapper_rt) : Unhandled Exception : {e}")
        raise StandardException(code='ER-0019', status_code=status.HTTP_400_BAD_REQUEST)