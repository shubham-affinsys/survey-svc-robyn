import importlib
import logging
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication, edit_subapplication_helper
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.selectors.get_path import get_path

logger = logging.getLogger(__name__)

SCREEN_ID_TO_BE_SKIPPED = []

def edit_subapplication(internal_reference: str, body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    logger.info("REACHED EDIT SUBAPPLICATION API")

    try:
        received_common_data = body['common_data']
        received_screen_data = body.get('data') or body.get('body')
        screen_name = body['screen_name']
        logger.info(f"Screen name : {screen_name}")
        tenant = identity['tenant']

        latest_subapp_object = get_latest_version_subapplication(internal_reference=internal_reference,
                                                                   tenant=identity['tenant'])
        logger.info(f"latest_subapp_object : {latest_subapp_object}")
        version_no = latest_subapp_object['version_no']
        external_reference = latest_subapp_object['external_reference']

        existing_screen_data = latest_subapp_object['data']
        existing_common_data = latest_subapp_object['common_data']
        existing_additional_data = latest_subapp_object['additional_data']

        updated_screen_data = existing_screen_data | received_screen_data
        updated_common_data = existing_common_data | received_common_data
        updated_additional_data = existing_additional_data

        record_update = {
            "data": updated_screen_data,
            "internal_reference": internal_reference,
            "tenant": tenant,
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
                tenant=tenant,
                headers=headers,
                query_params=query_params,
                latest_application_object=latest_subapp_object,
                received_screen_data=received_screen_data,
                received_common_data=received_common_data,
                updated_screen_data=updated_screen_data,
                updated_common_data=updated_common_data,
                updated_additional_data=updated_additional_data
            )
        except ModuleNotFoundError:
            logger.warning(f"Updating {screen_name} with default trigger Line 66")
            response = edit_subapplication_helper(data=record_update,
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