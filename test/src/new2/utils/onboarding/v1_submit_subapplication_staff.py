import importlib
import logging
import pytz
from datetime import datetime
from onboarding.helpers.v1.subapplication_utils import edit_subapplication_helper
from ...external_api.config.core_config import TIME_STAMP, SOURCE_BRANCH
from routing.utils import find_routing_entries
from routing.utils import perform_routing
from onboarding.selectors.get_path import get_path
from ...external_api.create_retail_cif_api import SUCCESS
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication

from .pick_routing_param import pick_routing_param

logger = logging.getLogger(__name__)

def submit_subapplication_staff(headers: dict, body: dict, identity: dict, query_params: dict):
    tenant = identity['tenant']
    internal_reference = body['internal_reference']
    subapplication_dict = get_latest_version_subapplication(internal_reference=internal_reference, tenant=tenant)
    logger.warning(f"the latest subapplication data ---- {subapplication_dict}")
    record_to_update = {
        "internal_reference": subapplication_dict.get("internal_reference", ""),
        "tenant": tenant,
        "queue_name": "Pending Approval",
        "queue_code": "LCAPPROVAL",
        "version_no": subapplication_dict.get('version_no', 1),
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

    response = edit_subapplication_helper(data=record_to_update,
                                        identity=identity,
                                        action='EDIT',
                                        change_summary=f'Application Submitted from remediation',
                                        # comments=comments['value'] if comments else None
                                        )
    if not response:
        logger.error(f"Failed to update subapplication {internal_reference}")
        return {"application_status": "Failed", 
                "message": f"Failed to update subapplication {internal_reference}"}
    
    result = {"application_status": SUCCESS, 
              "message": f"Subapplication {internal_reference} Submitted Successfully!"}
    
    return result