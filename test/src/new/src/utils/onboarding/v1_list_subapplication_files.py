from rest_framework import status
from lib.exception_handling import StandardException
from s3client.s3lib import S3Client
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication
from onboarding.helpers.v1.subapplication_utils import retrieve_subapplication_files_helper
import logging

logger = logging.getLogger(__name__)
from ...external_api.config.constants import SUCCESS

boto_client = S3Client()

def list_files(headers: dict, identity: dict, query_params: dict) -> dict:
    internal_reference = query_params.get('internal_reference')
    tenant = identity['tenant']
    logger.info(f"Internal Reference: {internal_reference} ------ Tenant: {tenant}")

    try:

        application_data = get_latest_version_subapplication(internal_reference=internal_reference, tenant=tenant)
        version_no = application_data.get('version_no')

        files_list = retrieve_subapplication_files_helper(internal_reference=internal_reference, tenant=tenant,
                                                       version_no=version_no)
        
        final_res = []
        if files_list:
            count = 0
            for file in files_list:
                obj_path = file['obj_path']
                bucket_name = file['bucket_name']
                link = boto_client.generate_pre_signed_link(bucket_name=bucket_name,
                                                            object_path=obj_path,
                                                            expires_in=10000)
                updated_count = count + 1
                count = updated_count
                result = {
                    'id': updated_count,
                    'file_name': file['external_file_name_reference'],
                    'file_extension': file['file_extension'],
                    'link': link
                }
                final_res.append(result)

        return {"status": SUCCESS, "files":final_res }
    except ValueError as e:
        logger.exception(f" Exception Occured (list_uploaded_files) : ValueError : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f" Exception Occured  (list_uploaded_files) : Unhandled Exception : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)