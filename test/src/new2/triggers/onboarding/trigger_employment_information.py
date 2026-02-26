from onboarding.helpers.v1.application_utils import edit_application_helper
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.application_utils import get_latest_version_application
from ...external_api.config.constants import SUCCESS
from ...wrappers.onboarding.wrappers.clarify_api_wrapper import clarify_api_wrapper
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
    logger.info("Reached employment Details")
    customer_type = existing_application_object['customer_type']
    logger.info(f"customer type is {customer_type}")
    application_data = get_latest_version_application(internal_reference=internal_reference, tenant=identity['tenant'])
    logger.info(f"Application Data: {application_data}")

    record_update = {
        "data": updated_screen_data,
        "additional_data": updated_additional_data,
        "tenant": identity['tenant'],
        "version_no":  version_no,
        "common_data": updated_common_data,
        "internal_reference": internal_reference,
        "last_action": "EDIT",
        "last_action_performed_by": identity['request_by_username'],
        "last_action_by_provider": identity['provider'],
        "last_action_performed_by_uuid": identity['request_by_uuid'],
        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        "last_modified_by_uuid": identity['request_by_uuid'],
        "last_modified_by": identity['request_by_username'],
        "last_modified_by_provider": identity['provider'],
        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
    }

    if customer_type == 'ntb':
        first_name = updated_screen_data["personal_information"]["first_name"]["value"]
        middle_name = updated_screen_data["personal_information"]["middle_name"]["value"]
        last_name = updated_screen_data["personal_information"]["last_name"]["value"]
        nationality = updated_screen_data["personal_information"]["nationality"]["value"]["label"]

        full_name = first_name + " " + middle_name + " " + last_name

        clarify_api_payload = {
            "nationality": nationality,
            "name": full_name,
        }
        clarify_check_result = clarify_api_wrapper(data=clarify_api_payload,
                                                   tenant=identity['tenant'],
                                                   internal_reference=internal_reference,
                                                   external_reference=internal_reference,
                                                   )

        if clarify_check_result["status"] == SUCCESS:
            updated_additional_data["clarify_check_result"] = clarify_check_result["details"]

        else:
            logger.info("Clarify API Failure")
            raise StandardException(code='ER-1114', detail=clarify_check_result['message'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
    else:
        first_name = updated_screen_data["secondary_personal_information"]["first_name"]["value"]
        middle_name = updated_screen_data["secondary_personal_information"]["middle_name"]["value"]
        last_name = updated_screen_data["secondary_personal_information"]["last_name"]["value"]
        nationality = updated_screen_data["secondary_personal_information"]["nationality"]["value"]["label"]

        full_name = first_name + " " + middle_name + " " + last_name
        clarify_api_payload = {
            "nationality": nationality,
            "name": full_name,
        }

        clarify_check_result = clarify_api_wrapper(data=clarify_api_payload,
                                                   tenant=identity['tenant'],
                                                   internal_reference=internal_reference,
                                                   external_reference=internal_reference,
                                                   )

        if clarify_check_result["status"] == SUCCESS:
            updated_additional_data["clarify_check_result"] = clarify_check_result["details"]

        else:
            logger.info("Clarify API Failure")
            raise StandardException(code='ER-1114', detail=clarify_check_result['message'],
                                    status_code=status.HTTP_400_BAD_REQUEST)

    response = edit_application_helper(data=record_update,
                                       identity=identity,
                                       action='EDIT',
                                       change_summary=f'Updated employment_information'
                                       )
    if response:
        return True
    else:
        raise StandardException(code='ER-1114', detail=ERROR_MESSAGES['E005'],
                                status_code=status.HTTP_400_BAD_REQUEST)
