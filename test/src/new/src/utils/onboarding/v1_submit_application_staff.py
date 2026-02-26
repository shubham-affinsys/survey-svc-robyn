import importlib
import logging
from datetime import datetime
import pytz

from ...utils.publishers.application_event_publish import publish_application_event
from ...external_api.config.journey_config import TIME_STAMP
from ...external_api.config.constants import SUCCESS
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from onboarding.helpers.v1.config.publish_to_eventlogger import publish_onboard_event
from ..v1_get_onboard_payload_for_triggers import get_onboard_payload_application_submit
from .v1_update_profile_attributes import update_profile_attributes
from .email_templates.account_verification_email_template import send_email_template_account_verification

logger = logging.getLogger(__name__)


def submit_application_staff(headers: dict, body: dict, identity: dict, query_params: dict):
    tenant = identity['tenant']
    internal_reference = body['internal_reference']
    application_dict = get_latest_version_application(internal_reference=internal_reference,
                                                      tenant=identity['tenant'])
    logger.warning(f"the latest application data ---- {application_dict}")
    
    logger.info(f"body received for submit application staff ---- {body}")

    # selectables = {
    #     "tenant": "tenant",
    #     "route_name": "route_name",
    #     "source_attributes": "source_attributes",
    #     "destination_attributes": "destination_attributes",
    #     "route_condition_id": "route_condition_id",
    #     "additional_attributes": "additional_attributes",
    #     "action_code": "action_code",
    #     "route_id": "route_id"
    # }
    # filters = {
    #     "source_branch_code": f'{source_branch_code}',
    #     "customer_type": f'{customer_type}',
    #     "from_queue_code": f'{queue_code}'

    # }
    # filter_paths = {
    #     "source_branch_code": 'source_attributes->>from_branch_code',
    #     "customer_type": 'source_attributes->>customer_type',
    #     "from_queue_code": 'source_attributes->>from_queue_code'
    # }
    # logger.warning(f"the filters are {filters}")
    # logger.warning(f"the filter paths are {filter_paths}")
    # logger.warning(f"the selectables are {selectables}")
    # logger.warning(f"the tenant is {tenant}")
    # routing_entries = find_routing_entries(selectables=selectables,
    #                                        tenant=tenant,
    #                                        filter_paths=filter_paths,
    #                                        filters=filters)
    # logger.warning(f"the routing entries are -- {routing_entries}")
    # routing_data = {}
    # routing_data = pick_routing_param(additional_data=additional_data,
    #                                   data=application_dict)

    logger.info(f"MOVING APPLICATION {internal_reference} TO VERIFY Q")
    # action_code = body['action_code']['value']['value']
    
    try:
        publish_application_event(
                payload=application_dict,
                event_type="STAFFSUBMIT",
                tenant="bbmaster"
            )
    except Exception as e:
                logger.error(f"Error publishing application event: {e}", exc_info=True)
    product_key = application_dict.get("product_key")

    try:
        record_update = {
            "tenant": tenant,
            "internal_reference": internal_reference,
            "version_no": application_dict["version_no"],
            "customer_type": "ntb",
            "queue_code": "QCOMPLIANCE",
            "queue_name": "Verification Pending",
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
        update_response = edit_application_helper(data=record_update,
                                                  identity=identity,
                                                  action='EDIT',
                                                  change_summary=f'self Submit'
                                                  )
        logger.warning(f"Update Response : {update_response}")
        send_email_template_account_verification(email_address=application_dict.get("data", {}).get("otp_verification", {}).get("email_id", {}).get("value", ""),internal_reference=internal_reference)
        # logger.info(f"PROFILE UPDATION FOR {internal_reference} STARTED")
        # update_profile_attributes(identity=identity,
        #                            internal_reference=internal_reference,
        #                            product_key=product_key)
        # logger.info(f"PROFILE UPDATION FOR {internal_reference} COMPLETED")
        # return {"status": SUCCESS, "message": f"Application {internal_reference} submitted Successfully!"}
        application_dict = get_latest_version_application(internal_reference=internal_reference,
                                                      tenant=identity['tenant'])
        onboard_payload = get_onboard_payload_application_submit(application_dict, identity)
        publish_onboard_event(onboard_payload, tenant)
        return {"status": SUCCESS,
                "message": "Application Submitted for Verification Successfully!"}
    
    except Exception as e:
        logger.error(f"Error while moving application {internal_reference} to VERIFY Q : {e}")
        raise e