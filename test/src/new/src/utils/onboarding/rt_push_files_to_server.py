import logging
import re
import pytz
from s3client.s3lib import S3Client
from ...wrappers.onboarding.wrappers.profits_file_upload_wrapper import profits_file_upload_wrapper
from datetime import datetime
from ...external_api.config.core_config import TIME_STAMP
from onboarding.helpers.v1.application_utils import retrieve_application_files_helper
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper

logger = logging.getLogger(__name__)
client = S3Client()


def retrieve_files_from_source(internal_reference: str, tenant: str, version_no:str):
    try:
        files_list = retrieve_application_files_helper(internal_reference=internal_reference, tenant=tenant,
                                                       version_no=version_no)
        filtered_files = list(filter(lambda file: re.search(r'(SELFIE|SIGNATURE)', file['obj_path']), files_list))
        

        if filtered_files:
            logger.info(f"Retrieved {len(filtered_files)} files for internal_reference '{internal_reference}'.")
            logger.info(f"the files are ----{filtered_files}")
            return filtered_files
        else:
            logger.warning(f"No files found for internal_reference '{internal_reference}'.")
            return []
    except Exception as e:
        logger.error(f"Error retrieving files from source: {e}")
        return []


def file_upload_test(identity:dict, tenant: str, internal_reference: str, version_no: str, custID: str):
    files = retrieve_files_from_source(internal_reference=internal_reference, tenant=tenant, version_no= version_no)

    if not files:
        logger.warning("No files retrieved; upload process not initiated.")
        return {"status": "FAILURE", "message": "No files to upload."}

    if not custID:
        logger.warning("Customer ID (custID) not found; cannot proceed with file uploads.")
        return {"status": "FAILURE", "message": "Customer ID not found."}

    all_files_uploaded = True  # To track overall status
    # errors = []  # To collect error messages``

    for file in files:
        try:
            data = {
                "custId": custID,
                "file_data": file
            }
            response = profits_file_upload_wrapper(
                data=data,
                tenant=tenant,
                internal_reference=internal_reference,
                external_reference=internal_reference
            )
            if response["status"] == "Success":
                logger.info(f"File {file} processed successfully.")
            else:
                logger.error(f"File {file} upload failed: {response['message']}")
                all_files_uploaded = False
                # errors.append(response['message'])
        except Exception as e:
            logger.error(f"Failed to process file {file}: {e}")
            all_files_uploaded = False
            # errors.append(str(e))

    if all_files_uploaded:
        try:
            record_update = {
                "internal_reference": internal_reference,
                "last_action": "EDIT",
                "file_upload_status": "Y",
                "tenant": tenant,
                "version_no":  version_no,
                "last_action_performed_by": identity['request_by_username'],
                "last_action_by_provider": identity['provider'],
                "last_action_performed_by_uuid": identity['request_by_uuid'],
                "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                "last_modified_by_uuid": identity['request_by_uuid'],
                "last_modified_by": identity['request_by_username'],
                "last_modified_by_provider": identity['provider'],
                "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
            }
            response = edit_application_helper(data=record_update,
                                                identity=identity,
                                                action='EDIT',
                                                change_summary=f'File upload Result'
                                            )
            logger.info(
                f"All files uploaded successfully. file_upload_status updated for internal_reference '{internal_reference}'.")
            return {"status": "SUCCESS",
                    "message": f"All files uploaded successfully for internal_reference '{internal_reference}'."}
        except Exception as e:
            logger.error(f"Failed to update file_upload_status for internal_reference '{internal_reference}': {e}")
            return {"status": "FAILURE",
                    "message": f"Failed to update file_upload_status for internal_reference '{internal_reference}': {e}"}
    else:
        logger.warning(f"Not all files were uploaded successfully for internal_reference '{internal_reference}'.")
        return {"status": "FAILURE",
                "message": f"Not all files were uploaded for internal_reference '{internal_reference}'."}
