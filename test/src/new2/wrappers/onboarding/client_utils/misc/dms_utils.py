import logging
import os
import uuid
from s3client.s3lib import S3Client

logger = logging.getLogger(__name__)
client = S3Client()

ETB_CUSTOMER = ['etb', 'ETB']
NTB_CUSTOMER = ['ntb', 'NTB']


class NuxeoFileUpload:
    @staticmethod
    def get_nuxeo_folder_name(customer_type, account_number, cif, internal_reference):
        uuid_ref = str(uuid.uuid4())[:8]
        try:
            if customer_type in ETB_CUSTOMER:
                flow_id = 'SEC'
            else:
                flow_id = 'PRI'
            if flow_id:
                if cif:
                    if account_number:
                        folder_name = f"{cif}_{account_number}_{flow_id}"
                    else:
                        folder_name = f"{cif}_NA_{flow_id}"
                else:
                    folder_name = f"{internal_reference}_{flow_id}"
            else:
                logger.warning(f"No Flow ID Found")
                folder_name = f"{cif}_{uuid_ref}"
        except Exception as e:
            logger.exception(f"Error in generating folder name")
            folder_name = f"{cif}_{uuid_ref}"
        return folder_name

    @staticmethod
    def delete_files_after_upload(file_name):
        if os.path.exists(file_name):
            os.remove(file_name)
            logger.info(f"The file {file_name} deleted Successfully")
        else:
            logger.info(f"The file {file_name} does not exist")
            return False
        return True
