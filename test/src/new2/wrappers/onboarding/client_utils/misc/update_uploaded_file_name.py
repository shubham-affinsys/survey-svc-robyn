import uuid
import logging

logger = logging.getLogger(__name__)


#todo add the new keys here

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
        "customer_selfie_base64": internal_reference + "_PHOTOGRAPH",
        "student_letter_sec_url": internal_reference + "_STUDENT_LETTER_SEC",
        "employment_letter_sec_url": internal_reference + "_EMPLOYMENT_LETTER_SEC",
        "student_letter_url": internal_reference + "_STUDENT_LETTER",
        "employment_letter_url": internal_reference + "_EMPLOYMENT_LETTER",
        "signature_upload_url":internal_reference + "_SIGNATURE",
        "additional_document_upload_url":internal_reference + "_ADDITIONAL_DOCUMENT",
        "remediation_document_url":internal_reference + "_REMEDIATION_DOCUMENT",
        "selfie_upload_url":internal_reference + "_SELFIE",
    }
    try:
        file_name = FILE_NAME_MATRIX[key]
        return file_name
    except Exception as e:
        logger.exception(f" Exception Occurred (get_file_name_sp) : (Unhandled Exception) : {e}")
        return str(uuid.uuid4())
