import logging
import os
from s3client.s3lib import S3Client
from .....external_api.DMS_Document_Creation_api import create_document
from .....external_api.DMS_File_Upload_api import file_upload
from ....client_api_wrappers.client_utils.misc.dms_utils import NuxeoFileUpload

logger = logging.getLogger(__name__)
client = S3Client()


def dms_upload_wrapper(internal_reference, external_reference, doc_code, batch_id, file_name, file_obj, folder_name,
                       tenant):
    """
    This is a Wrapper function to Upload files and Create documents in DMS Nuxeo

    INPUT: doc_code(which can be a sequential number from 0 ....) , batch_id (batch id generated from Nuxeo batch
           creation api), file_name (name of the file to be uploaded), file_obj(file object that needs to be uploaded)

    OUTPUT : status (success/failed) , status_code(201/400)
Customer
    """
    # try:
    #     from django_clamd.validators import validate_file_infection
    #     logger.info(f"Checking for malware ")
    #     validate_file_infection(file_obj)
    #     logger.info(f"{file_name} passed malware check")
    # except Exception as e:
    #     logger.info(f"Malware Found in file : {file_name} : {e}")
    #     logger.info(f"Failed to upload {file_name}")
    #     NuxeoFileUpload.delete_files_after_upload(file_name)
    #     return {"status": "success", "status_code": 400, "message": "Malware Found"}

    logger.info(f"File {file_name} with size - {os.path.getsize(file_name)}  being uploaded to Nuxeo")
    i = doc_code
    try:
        r3 = file_upload(
            internal_reference=internal_reference,
            data={
                "batchId": batch_id,
                "doc_number": i,
                "file_obj": file_obj,
                "file_name": file_name,
            },
            tenant=tenant,
            external_reference=external_reference,
        )
    except Exception as e:
        logger.info(f"Exception Found in file upload: {e}")
        NuxeoFileUpload.delete_files_after_upload(file_name)
        return {"status": "failed", "status_code": 400, "message": "Uncaught Exception"}

    try:
        if r3['status'] == 'success':
            r4 = create_document(
                internal_reference=internal_reference,
                folder_name=folder_name,
                batch_id=batch_id,
                file_name=file_name,
                doc_number=i,
                external_reference=external_reference,
            )
        else:
            return {"status": "failed", "status_code": 400, "message": "File Upload API Failure"}

    except Exception as e:
        logger.info(f"Exception Found in create document: {e}")
        NuxeoFileUpload.delete_files_after_upload(file_name)
        return {"status": "failed", "status_code": 400, "message": "Uncaught Exception"}

    NuxeoFileUpload.delete_files_after_upload(file_name)

    if r4['status'] == 'success':
        return {"status": "success", "status_code": 201, "message": "File Upload Successful"}
    else:
        return {"status": "failed", "status_code": 400, "message": "File Upload Failure"}
