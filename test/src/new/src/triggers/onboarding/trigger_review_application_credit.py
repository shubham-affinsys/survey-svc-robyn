from onboarding.helpers.v1.application_utils import edit_application_helper
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from ...external_api.config.journey_config import TIME_STAMP
from ...utils.onboarding.error_messages import ERROR_MESSAGES
import json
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
    
    logger.info("Reached Review Application")
    # updated_screen_data['review_application_credit']['comment']['value'] = ''
    updated_screen_data['review_application_credit']['action']['value'] = ''
    try:
        record_update = {
            "data": updated_screen_data,
            "internal_reference": internal_reference,
            "tenant": identity['tenant'],
            "version_no": version_no,
            "additional_data": updated_additional_data,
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
                                           change_summary=f'Updated account_preferences'
                                           )
        if response:
            return True
        else:
            raise StandardException(code='ER-1114', detail=ERROR_MESSAGES['E007'],
                                    status_code=status.HTTP_400_BAD_REQUEST)

    except StandardException as e:
        logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.exception(f"Exception occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)