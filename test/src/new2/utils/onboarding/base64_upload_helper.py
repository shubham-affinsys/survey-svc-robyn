from django.conf import settings
from lib.exception_handling import StandardException
from s3client.s3lib import S3Client
from django.core.exceptions import ValidationError
from onboarding.helpers.v1.application_utils import create_application_files_helper
from onboarding.helpers.v1.config.constants import SUCCESS, FAILED
from onboarding.helpers.v1.generic.file_retrieve_helper import CONTENT_TYPE_MAPPING

import logging

boto_client = S3Client()
logger = logging.getLogger(__name__)


def upload_application_file_helper(
        file_obj,
        data: dict,
        identity: dict,
        file_extension: str = None,
        enable_magic_check: bool = False,
        enable_clamav_check: bool = False,
        content_type_mapping: dict = CONTENT_TYPE_MAPPING,
        s3_link_expiry_timeout: int = settings.DEFAULT_S3_LINK_EXPIRY_TIMEOUT,
        bucket_name: str = settings.BUCKET_NAME,
        s3_client: S3Client = boto_client,
):
    try:
        content_type = content_type_mapping[file_extension.lower()]
        if enable_clamav_check:
            from django_clamd.validators import validate_file_infection
            validate_file_infection(file_obj)
        else:
            logger.warning(f"CLAMAV file Check Bypassed")

        if enable_magic_check:
            import magic
            mime_type_from_magic = magic.from_buffer(file_obj.read(), mime=True)
            if content_type.lower() != mime_type_from_magic:
                logger.exception(f"Magic Check Failure :{content_type}, Detected : {mime_type_from_magic} ")
                return {"status": FAILED, "message": "Failed to Upload File"}
            logger.warning(f"Magic Check Passed :{content_type}, Detected : {mime_type_from_magic}")
        else:
            logger.warning(f"Magic file Check Bypassed")

        object_path = data['object_path']
        file_upload_result = s3_client.put_object_and_get_pre_signed_link(
            bucket_name=bucket_name,
            data=file_obj,
            object_path=object_path,
            expires_in=s3_link_expiry_timeout,
            content_type=content_type)

        if file_upload_result:
            file_data = {
                "tenant": identity['tenant'],
                "internal_reference": data['internal_reference'],
                "external_reference": data['external_reference'],
                "version_no": data['version_no'],
                "screen_name": data['screen_name'],
                "key_name": data['key_name'],
                "bucket_name": bucket_name,
                "obj_path": data['object_path'],
                "internal_file_name_reference": data['internal_file_name_reference'],
                "external_file_name_reference": data['external_file_name_reference'],
                "file_extension": data['file_extension'],
                "content_type": data['content_type'],
                "uploaded_by_uuid": identity['request_by_uuid'],
                "uploaded_by": identity['request_by_username'],
                "uploaded_by_provider": identity['provider'],
                "upload_timestamp": data['upload_timestamp'],
                "file_upload_status": data['file_upload_status']
            }

            update_status = create_application_files_helper(data=file_data, identity=identity)
            if update_status:
                return {"status": SUCCESS, "result": {"path": file_upload_result}}
            else:
                logger.info("Failed to Upload file")
                return {"status": FAILED, "message": "File Upload Failure"}
        else:
            logger.info("Failed to Upload file")
            return {"status": FAILED, "message": "File Upload Failure"}

    except KeyError as e:
        logger.exception(f"Exception Occurred (upload_application_file_helper) : (KeyError) : {e}")
        return {"status": FAILED, "message": "Failed to Upload File"}
    except ValueError as e:
        logger.exception(f"Exception Occurred (upload_application_file_helper) : (ValueError) : {e}")
        return {"status": FAILED, "message": "Failed to Upload File"}
    except ValidationError as e:
        logger.exception(f"ValidationError Occurred (upload_application_file_helper) : (ValueError) : {e}")
        return {"status": FAILED, "message": "Failed to Upload File"}
    except StandardException as e:
        logger.exception(f"StandardException Occurred (upload_application_file_helper) : (StandardException) : {e}")
        return {"status": FAILED, "message": "Failed to Upload File"}
    except Exception as e:
        logger.exception(f" Exception Occurred (upload_application_file_helper) : (Unhandled Exception) : {e}")
        return {"status": FAILED, "message": "Failed to Upload File"}
