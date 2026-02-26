import logging
import json
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication
from processconfig.utils import retrieve_process
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.product_utils import retrieve_product_helper

logger = logging.getLogger(__name__)

QueueId_Mode_Mappings = {
    "all_applications": "view",
    "amend_applications": "amend",
    "review_applications": "verify",
    "verify_applications": "verify",
    "approve_applications": "verify",
    "exception_applications": "verify",
    "remediation_applications": "verify",
    "subapplications": "verify",
}

QUEUEID_PROCESS_MAPPINGS = {
    "all_contracts": "loan_contract_all",
    "drafted_contracts": "loan_contract_drafted",
    "approval_contracts": "loan_contract_approval",
    "disbursal_contracts": "loan_contract_disbursal",
    "pending_signature_contracts": "loan_contract_pending_signature",
    "request_contracts": "loan_contract_request",
    "success_contracts": "loan_contract_success",
}


def fetch_subapplication_screens(headers: dict,
                                 body: dict,
                                 identity: dict,
                                 query_params: dict
                                 ):
    logger.warning(f"the body is {body}")
    logger.warning(f"the query_params is {query_params}")
    logger.warning(f"the headers is {headers}")
    logger.warning(f"the identity is {identity}")
    internal_reference = body.get("row_data", {}).get("application_reference", "")
    queue_id = body.get("queue_id", "")
    
    logger.warning(f"the reference number of customer is {internal_reference}")
    latest_application_object = get_latest_version_subapplication(internal_reference=internal_reference,
                                                                  tenant=identity['tenant'])
    if latest_application_object['application_type'] == 'loan_contract':
        process_id = QUEUEID_PROCESS_MAPPINGS[queue_id]
        process = retrieve_process(process_id=process_id, tenant=identity['tenant'])
        if not process:
            logger.error(f"Process with ID {process_id} not found for tenant {identity['tenant']}")
            raise StandardException(
                message="Process not found",
                status_code=status.HTTP_404_NOT_FOUND,
                error_code="PROCESS_NOT_FOUND"
            )
        logger.info(f"Process is : {process}")
        output = process.get("process_list", [])
        return {"process_list": output, "process_type": "multiple"}

    logger.warning(f"latest object is -- {latest_application_object}")
    mode = QueueId_Mode_Mappings[queue_id]
    application_type = latest_application_object.get("application_type")
    customer_type = latest_application_object.get("customer_type")
    process_id = "_".join([application_type, customer_type, mode, "queue"])
    product_key = latest_application_object.get("product_key")
    product = retrieve_product_helper(product_key=product_key, tenant=identity['tenant'])
    modes = product.get('product_metadata', {}).get('modes')
    logger.info(f"Received is : {mode}, {product_key}")
    product = retrieve_product_helper(product_key=product_key, tenant=identity['tenant'])
    modes = product.get('product_metadata', {}).get('modes')
    logger.info(f"Received is : {mode}, {product_key}")
    logger.info(f"product Received is : {product}")
    logger.info(f"modes is : {modes}")
    logger.info(f"product Received is : {product}")
    logger.info(f"modes is : {modes}")
    if latest_application_object.get('application_type') == 'retail':
        output = [
            {
                "screen_id": "resubmit_subapp",
                "screen_name": "Resubmit Subapplication",
                "disable": False
            }
        ]
    else:
        process = retrieve_process(process_id=process_id, tenant=identity['tenant'])
        if not process:
            logger.error(f"Process with ID {process_id} not found for tenant {identity['tenant']}")
            raise StandardException(
                message="Process not found",
                status_code=status.HTTP_404_NOT_FOUND,
                error_code="PROCESS_NOT_FOUND"
            )
        logger.info(f"Process is : {process}")
        output = process.get("process_list", [])

    return {"process_list": output, "process_type": "single_grouped"}
