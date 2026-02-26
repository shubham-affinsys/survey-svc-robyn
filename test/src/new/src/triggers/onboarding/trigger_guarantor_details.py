from onboarding.helpers.v1.application_utils import edit_application_helper
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from ...utils.onboarding.helpers.extract_exception_reasons import get_exception_reasons_for_coapplicants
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
    logger.info("Reached Guarantor details")

    table_list = updated_common_data.get("guarantor_list", [])
    logger.info(f"Guarantor list : {table_list}")

    exception_reasons = get_exception_reasons_for_coapplicants(table_list)
    logger.info(f"Exception reasons extracted : {exception_reasons}")
    updated_common_data["guarantor_exception_reasons"] = exception_reasons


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
    }

    response = edit_application_helper(data=record_update,
                                       identity=identity,
                                       action='EDIT',
                                       change_summary=f'Updated name_address_information'
                                       )
    if response:
        return True
    else:
        raise StandardException(code='ER-1114', detail=ERROR_MESSAGES['E004'],
                                status_code=status.HTTP_400_BAD_REQUEST)
