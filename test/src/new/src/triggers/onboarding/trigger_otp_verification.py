from onboarding.helpers.v1.application_utils import edit_application_helper
from profile_toolkit.profile_operators.synchronous.profile import ProfileManager
from profile_toolkit.profile_operators.serializers import (
    ProfileMutator,
)
from onboarding.helpers.v1.generic.profile_utils import *
from pydantic import TypeAdapter
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from ...wrappers.onboarding.wrappers.dedup_api_wrapper import dedup_wrapper
from ...external_api.config.constants import SUCCESS, FAILED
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
    customer_type = existing_application_object['customer_type']
    logger.info(f"customer type is {customer_type}")
    logger.info("Reached Contact Details")
    logger.info(f"Addtional data received : {updated_additional_data} ")
    phone_number = updated_screen_data['otp_verification']["phone_number"]["value"]
    phone_number = phone_number.removeprefix("+")

    if "profile_id" not in updated_additional_data:
        data = {
            "phone_number": phone_number,
            "channel_name": "onboarding",
            "channel_id": phone_number,
        }
        profile_object = ProfileService(identity["tenant"])
        profile_manager = ProfileManager(identity["tenant"])
        payload = profile_object.transform_payload(data)
        data = TypeAdapter(ProfileMutator).validate_python(payload)
        profile = profile_manager.create(data)
        profile_id = profile['profile_id']
        logger.info(f"Profile created with profile_id : {profile_id}")
        updated_additional_data["profile_id"] = profile_id

    record_update = {
        "data": updated_screen_data,
        "additional_data": updated_additional_data,
        "tenant": identity['tenant'],
        "version_no": version_no,
        "internal_reference": internal_reference,
        "common_data": updated_common_data,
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

    response = edit_application_helper(data=record_update,
                                       identity=identity,
                                       action='EDIT',
                                       change_summary=f'Updated otp_verification'
                                       )
    if response:
        return {"internal_reference": internal_reference, "external_reference": external_reference}
    else:
        raise StandardException(code='ER-1114', detail=ERROR_MESSAGES['E003'],
                                status_code=status.HTTP_400_BAD_REQUEST)
