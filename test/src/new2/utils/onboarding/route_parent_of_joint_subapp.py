from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
import logging
import pytz
from datetime import datetime
from ...external_api.config.core_config import TIME_STAMP, SOURCE_BRANCH
from .param_queue_code_mapping import getPathParam
from ..build_subapplications.retrieve_subapps import retrieve_respective_subapps

logger = logging.getLogger(__name__)

def route_parent(parent_ref: str,
                 tenant: str,
                 identity: dict) -> bool:
    
    parent_dict = get_latest_version_application(tenant=tenant, internal_reference=parent_ref)
    if not parent_dict:
        return False
    
    selectables = {
        "internal_reference": "internal_reference",
        "external_reference": "external_reference",
        "product_name": "product_name",
        "version_no": "version_no",
        "application_type": "application_type",
        "additional_data": "additional_data",
        "product_key": "product_key",
        "last_modified": "last_action_perform_timestamp",
        "customer_name": "additional_keys->>customer_name",
        "queue_code": "queue_code",
        "queue_name": "queue_name",
        "tenant": "tenant",
        "created_by": "create_by",
        "parent_ref": "parent_reference",
        "common_data": "common_data",
        "queue_code": "queue_code",
        "additional_keys": "additional_keys",
        "application_status": "queue_name",
        "cif": "additional_keys->>cif",
        "account_number": "additional_keys->>account_num1"
    }

    subapps = retrieve_respective_subapps(parent_ref=parent_ref, 
                                tenant=tenant, 
                                selectables=selectables)
    
    queues = dict()
    for subapp in subapps:
        queue_code = subapp.get("queue_code", "")
        if queue_code:
            path_param = getPathParam(queue_code)
            if path_param:
                queues[path_param] = True
    
    record_update = {
        "internal_reference": parent_dict.get("internal_reference", ""),
        "tenant": tenant,
        "additional_keys": {
            "queues": queues
        },
        "version_no": parent_dict.get('version_no', 1),
        "last_action": "EDIT",
        "last_action_performed_by": identity["request_by_username"],
        "last_action_by_provider": identity["provider"],
        "last_action_performed_by_uuid": identity["request_by_uuid"],
        "last_action_perform_timestamp": datetime.now(
            pytz.timezone(TIME_STAMP)
        ),
        "last_modified_by_uuid": identity["request_by_uuid"],
        "last_modified_by": identity["request_by_username"],
        "last_modified_by_provider": identity["provider"],
        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
    }

    response = edit_application_helper(data=record_update,
                                        identity=identity,
                                        action='EDIT',
                                        change_summary=f"Application now visible in multiiple queues"
    )
    if not response:
        logger.error(f"Failed to update parent application {parent_ref}")
        return False
    logger.info(f"Parent application {parent_ref} updated successfully with queues: {queues}")
    return True