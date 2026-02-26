import logging
from processconfig.utils import get_process_by_filters

logger = logging.getLogger(__name__)

QueueId_Mode_Mappings = {
    "all_applications": "all",
    "amend_applications": "amend",
    "review_applications": "review",
    "verify_applications": "verify",
    "rbo_reviewer_applications": "rbo_reviewer",
    "rbo_checker_applications": "rbo_checker",
    "exception_applications": "exception",
    "governance_applications": "governance",
    "remediation_applications": "remediate",
    "etb_all_applications": "all",
    "etb_amend_applications": "amend",
    "etb_review_applications": "review",
    "etb_verify_applications": "verify",
    "etb_rbo_reviewer_applications": "rbo_reviewer",
    "etb_rbo_checker_applications": "rbo_checker",
    "etb_exception_applications": "exception",
    "etb_governance_applications": "governance",
    "etb_remediation_applications": "remediate",
}



def fetch_application_screens(headers: dict,
                              body: dict,
                              identity: dict,
                              query_params: dict
                              ):
    internal_reference = body.get("row_data", {}).get("application_reference", "")
    product_key = body.get("row_data", {}).get("product_key", "")
    queue_id = body.get("queue_id", "")
    logger.warning(f"the reference number of customer is for getting process is {internal_reference}")
    mode = QueueId_Mode_Mappings[queue_id]

    selectables = {
        "process_id": "process_id",
    }

    filters = {
        "tenant": identity.get("tenant"),
        "product_key": f"%{product_key}%",
        "mode": mode
    }

    filter_paths = {
        "tenant": "tenant",
        "product_key": "conditions->>product_key",
        "mode": "conditions->>mode"
    }

    process_config = get_process_by_filters(
        selectables=selectables,
        filters=filters,
        filter_paths=filter_paths,
        tenant=identity.get("tenant")
    )
    if process_config:
        process_list = process_config["process_list"]
    else:
        logger.exception("Process Config Not Found")
        process_list = []
    return {
        "process_list": process_list,
        "process_type": "multiple"
    }
