import uuid
from datetime import datetime
import pytz
from onboarding.helpers.v1.subapplication_utils import upload_subapplication_file_helper, get_latest_version_subapplication
from onboarding.helpers.v1.config.constants import SUCCESS, FAILED
from rest_framework import status
from lib.exception_handling import StandardException
import logging
from .error_messages import ERROR_MESSAGES

logger = logging.getLogger(__name__)

TIME_STAMP = 'UTC'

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


def get_file_name(key: str, internal_reference: str) -> str:
    """
    The get_file_name function takes in a key and an internal_reference.
    It then returns the file name that corresponds to the key, using the internal reference as a prefix.

    :param key: str: Get the file name from file_name_matrix
    :param internal_reference: str: Create the file name
    :return: The file name for the given key
    """
    FILE_NAME_MATRIX = {
        "google_check_url": internal_reference + "_GOOGLE_CHECK",
        "primary_id_back_url": internal_reference + "_PRIMARY_ID_BACK",
        "primary_id_upload_url": internal_reference + "_PRIMARY_ID",
        "secondary_document_upload_url": internal_reference + "_SECONDARY_ID",
        "world_check_base64": internal_reference + "_WORLD_CHECK",
        "google_check": internal_reference + "_GOOGLE_CHECK",
        "extended_due": internal_reference + "_EDD",
        "risk_score": internal_reference + "_RISK",
        "display_application_face": internal_reference + "_FACECHIP",
        "url": internal_reference + "_LIVENESS",
        "signature_base64": internal_reference + "_SIGN",
        "signature_document_upload_url": internal_reference + "_SIGNATURE",
        "signature_upload_pad": internal_reference + "_SIGNATURE_PAD",
        "path_base64": internal_reference + "_COB_APPLICATION",
        "passport_kyc_base64": internal_reference + "_PASSPORT",
        "primary_id_upload": internal_reference + "_PRIMARY_ID",
        "primary_id_back": internal_reference + "_PRIMARY_ID_BACK",
        "customer_selfie_base64": internal_reference + "_PHOTOGRAPH",
        "student_letter_sec_url": internal_reference + "_STUDENT_LETTER_SEC",
        "employment_letter_sec_url": internal_reference + "_EMPLOYMENT_LETTER_SEC",
        "student_letter_url": internal_reference + "_STUDENT_LETTER",
        "employment_letter_url": internal_reference + "_EMPLOYMENT_LETTER",
        "signature_upload_url": internal_reference + "_SIGNATURE",
        "additional_document_upload_url": internal_reference + "_ADDITIONAL_DOCUMENT",
        "remediation_document_url": internal_reference + "_REMEDIATION_DOCUMENT",
        "additional_document_1_url": internal_reference + "_ADDITIONAL_DOCUMENT_1",
        "additional_document_2_url": internal_reference + "_ADDITIONAL_DOCUMENT_2",
        "additional_document_3_url": internal_reference + "_ADDITIONAL_DOCUMENT_3",
        "selfie_upload_url": internal_reference + "_SELFIE",
        "rbo_document_url": internal_reference + "_RBO_DOCUMENT",
    }
    
    try:
        if key in FILE_NAME_MATRIX:
            return FILE_NAME_MATRIX[key]
        
        if key.startswith("additional_document_url_") and key != "additional_document_upload_url":
            try:
                index = key.split("additional_document_url_")[1]
                if index.isdigit():
                    return f"{internal_reference}_ADDITIONAL_DOCUMENT_{index.upper()}"
                else:
                    logger.warning(f"Invalid index in key '{key}': index must be numeric")
                    return str(uuid.uuid4())
            except (IndexError, AttributeError) as e:
                logger.warning(f"Failed to parse dynamic key '{key}': {e}")
                return str(uuid.uuid4())
        
        logger.warning(f"Key '{key}' not found in FILE_NAME_MATRIX")
        return str(uuid.uuid4())
        
    except Exception as e:
        logger.exception(f"Exception Occurred (get_file_name_sp) : (Unhandled Exception) : {e}")
        return str(uuid.uuid4())


def upload_file_subapplication(request, headers: dict, query_params, identity: dict):
    file = request.FILES['file']
    tenant = identity['tenant']
    key_name = request.data.get("key_name")
    screen_name = request.data.get("screen_name")
    internal_reference = request.data.get("internal_reference")
    file_extension = file.name.split(".")[-1]
    content_type = CONTENT_TYPE_MAPPING[file_extension.lower()]
    file_name = get_file_name(key=key_name, internal_reference=internal_reference)

    latest_application_object = get_latest_version_subapplication(internal_reference=internal_reference,
                                                               tenant=identity['tenant'])
    version_no = latest_application_object['version_no']

    object_path = f"{tenant}_files/{internal_reference}_{version_no}/{file_name}.{file_extension}"

    full_file_name = f"{file_name}.{file_extension}"

    if latest_application_object:
        data = {
            "key_name": key_name,
            "screen_name": screen_name,
            "internal_reference": internal_reference,
            "external_reference": latest_application_object['external_reference'],
            "version_no": version_no,
            "object_path": object_path,
            "internal_file_name_reference": full_file_name,
            "external_file_name_reference": full_file_name,
            "file_extension": file_extension,
            "content_type": content_type,
            "upload_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "file_upload_status": "N"
        }
        res = upload_subapplication_file_helper(
            file_obj=file,
            data=data,
            identity=identity,
            file_extension=file_extension,
            enable_magic_check=False,
            enable_clamav_check=False,
            content_type_mapping=CONTENT_TYPE_MAPPING
        )
        if res['status'] == SUCCESS:
            return res['result']
        else:
            logger.exception(f"Failed to Upload File")
            raise StandardException(code="ER-9999", detail=ERROR_MESSAGES['U001'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
    else:
        logger.exception(f"Failed to Upload File")
        raise StandardException(code="ER-9999", detail=ERROR_MESSAGES['U002'], status_code=status.HTTP_400_BAD_REQUEST)
