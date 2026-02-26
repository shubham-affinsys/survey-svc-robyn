from onboarding.helpers.v1.application_utils import edit_application_helper
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException

from ...email_templates.onboarding_initiation_email import initiate_onboarding_email
from ...external_api.config.constants import SUCCESS
from ...external_api.utils.get_full_name import get_full_name
from ...wrappers.onboarding.wrappers.kra_pin_check_wrapper import kra_pin_check_wrapper
from ...wrappers.onboarding.wrappers.iprs_api_wrapper import iprs_wrapper
from ...external_api.config.journey_config import TIME_STAMP
from ...utils.onboarding.error_messages import ERROR_MESSAGES

import logging

logger = logging.getLogger(__name__)


def update_screen(identity: dict,
                  internal_reference: str,
                  external_reference: str,
                  version_no: str,
                  headers: dict,
                  query_params: dict,
                  existing_application_object: dict,
                  received_screen_data: dict,
                  received_common_data: dict,
                  updated_screen_data: dict,
                  updated_common_data: dict,
                  updated_additional_data: dict):
    logger.info("Reached Personal Details")
    first_name = updated_screen_data['personal_information_fr']["first_name"]["value"]
    middle_name = updated_screen_data['personal_information_fr']["middle_name"]["value"]
    last_name = updated_screen_data['personal_information_fr']["last_name"]["value"]
    id_type = updated_screen_data['personal_information_fr']["primary_id_type"]["value"]["value"]
    logger.info(f"Id type is ----- {id_type}")

    logger.info("Reached kra pin check")
    customer_type = existing_application_object['customer_type']
    logger.info(f"customer type is {customer_type}")
    sol_id = updated_screen_data['personal_information_fr']["branch_selection"]["value"]["value"]
    logger.info(f"values: sol_id {sol_id}")

    record_update = {
        "data": updated_screen_data,
        "additional_data": updated_additional_data,
        "internal_reference": internal_reference,
        "tenant": identity['tenant'],
        "version_no":  version_no,
        "common_data": updated_common_data,
        "last_action": "EDIT",
        "last_action_performed_by": identity['request_by_username'],
        "last_action_by_provider": identity['provider'],
        "last_action_performed_by_uuid": identity['request_by_uuid'],
        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        "last_modified_by_uuid": identity['request_by_uuid'],
        "last_modified_by": identity['request_by_username'],
        "last_modified_by_provider": identity['provider'],
        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        "additional_keys": {
            "created_at_branch_code": sol_id,
            "created_at_branch_type": "BRANCH",
            "application_branch_code": sol_id,
            "application_branch_type": "BRANCH",
            "present_at_branch_code": sol_id,
            "present_at_branch_type": "BRANCH",
            "first_name": first_name,
            "customer_name": f"{first_name} {last_name}"
        }
    }

    response = edit_application_helper(data=record_update,
                                       identity=identity,
                                       action='EDIT',
                                       change_summary=f'Updated personal_information_fr'
                                       )
    if response:
        # initiate_onboarding_email(email_address=updated_screen_data.get('otp_verification', {}).get('email_id', {}).get('value', ''),
        #                           customer_name=f"{first_name} {last_name}",
        #                           branch_name=updated_screen_data.get('personal_information_fr', {}).get('branch_selection', {}).get('value', {}).get("label", ''),
        #                           rm_name='Sarah Lohia',
        #                           rm_email='sarah.lohia@bokbank.sr',
        #                           )
        return True
    else:
        raise StandardException(code='ER-1114', detail=ERROR_MESSAGES['E004'],
                                status_code=status.HTTP_400_BAD_REQUEST)
