import json
import logging
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from ...utils.onboarding.email_templates.application_rejection_email_template import send_email_template_application_rejection
from ...utils.onboarding.sms_templates.application_rejection_sms_template import account_rejection_sms_template
from onboarding.helpers.v1.application_utils import edit_application_helper
from ...wrappers.onboarding.wrappers.sms_api_wrapper import sms_api_wrapper
from ...external_api.create_retail_cif_api import SUCCESS
from ...external_api.config.core_config import TIME_STAMP
from ...external_api.config.constants import QUEUE_NAME_MAPPINGS

logger = logging.getLogger(__name__)

def submit_application(headers: dict,
                       routing_payload: dict,
                       route_dump: dict,
                       application_dict: dict,
                       destination_attributes: dict,
                       additional_attributes: dict,
                       identity: dict,
                       query_params: dict,
                       comments: str = None):
    try:    
        tenant = identity['tenant']
        internal_reference = application_dict.get('internal_reference')
        external_reference = application_dict.get('external_reference')
        version_no = application_dict.get('version_no')
        to_branch_code= route_dump["destination_attributes"]["to_branch_code"]
        to_role_code = route_dump["destination_attributes"]["to_role_code"]
        to_queue_code = route_dump["destination_attributes"]["to_queue_code"]

        logger.info("Do Not Call Core Banking !!!!!")
        result = {"status": SUCCESS, "result": {
            "message": f"Application {internal_reference} Submitted Successfully!"}}
        logger.debug(
            f"Updating to branch : {to_branch_code}, role : {to_role_code}, queue : {to_queue_code}")

        record_update = {
            "internal_reference": internal_reference,
            "additional_keys": {
                "present_at_branch_code": to_branch_code,
                "role_code": to_role_code,
            },
            "queue_code": to_queue_code,
            "queue_name": QUEUE_NAME_MAPPINGS[to_queue_code],
            "last_action": "EDIT",
            "version_no": version_no,
            "tenant": tenant,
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
            change_summary=f'Application {internal_reference} Rejected',
            comments=comments
        )

        if response:
            logger.info(f"Application updated successfully")
        else:
            raise StandardException(code='ER-1114', detail="Cannot Process the application right now, Please try again later", status_code=status.HTTP_400_BAD_REQUEST)
        return result
    

    except StandardException as e:
        logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.error(f"Error: {e}")
        raise StandardException(code='ER-1114', detail="Cannot Process the application right now, Please try again later", status_code=status.HTTP_400_BAD_REQUEST)



