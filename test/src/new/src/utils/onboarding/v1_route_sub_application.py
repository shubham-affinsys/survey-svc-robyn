import logging, json
import pytz
from datetime import datetime
from rest_framework import status
from lib.exception_handling import StandardException
from ..build_subapplications.loan_contract_routing import get_destination_attributes
from .v1_get_loan_contract_payload import get_publish_contract_payload
from onboarding.helpers.v1.config.publish_loan_contract import publish_loan_contract_amqp
from ...external_api.config.core_config import TIME_STAMP, SUCCESS
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from onboarding.helpers.v1.subapplication_utils import edit_subapplication_helper, get_latest_version_subapplication
from .v1_get_payload_for_profile import get_payload_for_profile
from onboarding.helpers.v1.config.publish_to_profile import publish_to_profile


logger = logging.getLogger(__name__)

def route_sub_application(headers: dict, body: dict, identity: dict, query_params: dict):
    try:
        tenant = identity['tenant']
        internal_reference = body['internal_reference']
        action_code= body['action_code']['value']['value']

        comments = body.get("comments", "").get("value", "")

        subapp_dict = get_latest_version_subapplication(internal_reference=internal_reference, tenant=tenant)
        current_queue = subapp_dict['queue_code']
        product_details = retrieve_product_helper(product_key=subapp_dict['product_key'], tenant=tenant)
        version_no = subapp_dict['version_no']

        destination_attributes = get_destination_attributes(current_queue=current_queue, action_code=action_code)

        if not destination_attributes:
            logger.error(f"No destination attributes found for action code {action_code} in queue {current_queue}.")
            return {"error": "No valid routing found for the given action code."}
        logger.info(f"Routing subapplication {internal_reference} to queue {destination_attributes['to_queue_code']} with action code {action_code}.")
        record_update = {
            "tenant": tenant,
            "internal_reference": internal_reference,
            "version_no": subapp_dict["version_no"],
            "queue_code": destination_attributes['to_queue_code'],
            "queue_name": destination_attributes['status'],
            "last_action": "EDIT",
            "version_no": version_no,
            "last_action_performed_by": identity['request_by_username'],
            "last_action_by_provider": identity['provider'],
            "last_action_performed_by_uuid": identity['request_by_uuid'],
            "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "last_modified_by_uuid": identity['request_by_uuid'],
            "last_modified_by": identity['request_by_username'],
            "last_modified_by_provider": identity['provider'],
            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
        }

        result = {
            "application_status": SUCCESS,
            "message": f"Application {internal_reference} Processed Successfully!"
        }

        if destination_attributes.get("to_queue_code") == "LCSUCCESS":
            payload = get_publish_contract_payload(subapp_dict, product_details, identity)
            logger.info(f"Payload for publishing loan contract: {payload}")
            publish_loan_contract_amqp(data=payload, tenant=tenant)
            profile_payload = get_payload_for_profile(subapp_dict, product_details, identity)
            publish_to_profile(data=profile_payload, tenant=tenant)

        if destination_attributes.get("to_queue_code") == "LCREJECTED":
            record_update["rejected_by_uuid"] = identity['request_by_uuid']
            record_update["rejected_by"] = identity['request_by_username']
            record_update["rejected_by_provider"] = identity['provider']
            record_update["rejected_timestamp"] = datetime.now(pytz.timezone(TIME_STAMP))

        response = edit_subapplication_helper(data=record_update,
                                                  identity=identity,
                                                  action='EDIT',
                                                  change_summary=f'Application {internal_reference} Routed to {destination_attributes["to_queue_code"]}',
                                                  comments=comments
                                                  )
        if response:
            logger.info(f"Application updated successfully")
        else:
            raise StandardException(code='ER-1114',
                                    detail="Cannot Reject the application currently, Please try again later",
                                    status_code=status.HTTP_400_BAD_REQUEST)
        return result
    
    except StandardException as e:
        logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.error(f"Error: {e}")
        raise StandardException(code='ER-1114',
                                detail="Something went wrong, Please try again later",
                                status_code=status.HTTP_400_BAD_REQUEST)
