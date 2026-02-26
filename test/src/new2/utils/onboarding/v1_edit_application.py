import importlib
import logging
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.selectors.get_path import get_path

logger = logging.getLogger(__name__)

SCREEN_ID_TO_BE_SKIPPED = ["review_application"]


def edit_application(internal_reference: str, body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        received_common_data = body['common_data']
        received_screen_data = body['data']
        screen_name = body['screen_name']
        logger.info(f"Screen name : {screen_name}")
        tenant = identity['tenant']

        latest_application_object = get_latest_version_application(internal_reference=internal_reference,
                                                                   tenant=identity['tenant'])
        logger.info(f"latest_application_object : {latest_application_object}")
        version_no = latest_application_object['version_no']
        external_reference = latest_application_object['external_reference']

        existing_screen_data = latest_application_object['data']
        existing_common_data = latest_application_object['common_data']
        existing_additional_data = latest_application_object['additional_data']

        updated_screen_data = existing_screen_data | received_screen_data
        logger.info(f"updated_screen_data : {updated_screen_data}")
        updated_common_data = existing_common_data | received_common_data
        updated_additional_data = existing_additional_data

        record_update = {
            "data": updated_screen_data,
            "internal_reference": internal_reference,
            "additional_data": updated_additional_data,
            "common_data": updated_common_data
        }
        if screen_name in SCREEN_ID_TO_BE_SKIPPED:
            return {
                "internal_reference": internal_reference,
                "external_reference": external_reference
            }
        logger.info(f"Updating {screen_name} with custom trigger -- LINE 46")
        try:
            logger.warning(f"the path is ---- {get_path(tenant)}.triggers.onboarding.trigger_{screen_name}")
            trigger_util = importlib.import_module(f"{get_path(tenant)}.triggers.onboarding.trigger_{screen_name}")
            logger.warning(f"Updating {screen_name} with custom trigger -- LINE 50")
            response = trigger_util.update_screen(
                internal_reference=internal_reference,
                version_no=version_no,
                identity=identity,
                headers=headers,
                query_params=query_params,
                latest_application_object=latest_application_object,
                received_screen_data=received_screen_data,
                received_common_data=received_common_data,
                updated_screen_data=updated_screen_data,
                updated_common_data=updated_common_data,
                updated_additional_data=updated_additional_data
            )

        except ModuleNotFoundError:
            logger.warning(f"Updating {screen_name} with default trigger Line 66")
            response = edit_application_helper(data=record_update,
                                               identity=identity,
                                               action='EDIT',
                                               change_summary=f'Updated {screen_name}'
                                               )
        if response:
            return {
                "internal_reference": internal_reference,
                "external_reference": external_reference
            }
        else:
            raise
    except StandardException as e:
        logger.exception(f"StandardException occurred (edit_application) : UnHandled Exception : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred (edit_application) : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
