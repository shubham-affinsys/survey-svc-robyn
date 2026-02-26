from datetime import datetime
import pytz
from onboarding.helpers.v1.application_utils import create_application_helper, get_latest_version_application
import logging
from onboarding.helpers.v1.config.publish_to_eventlogger import publish_onboard_event
from ..v1_get_onboard_payload_for_triggers import get_onboard_payload_application_create
from pydantic import ValidationError
from lib.exception_handling import StandardException
from rest_framework import status
from .error_messages import ERROR_MESSAGES
from .v1_filter_products import filter_products
from ...external_api.config.constants import QUEUE_NAME_MAPPINGS
from ...external_api.config.core_config import TIME_STAMP
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from processconfig.utils import get_process_by_filters

logger = logging.getLogger(__name__)

NTB_PROVIDER_NAME = 'ntb-customers'
AGENT_PROVIDER_NAME = 'agents'
INTERNAL_PROVIDER_NAME = 'internal-users'


def generate_internal_reference():
    """
    The generate_internal_reference function generates a unique reference number for each transaction.
    It uses the current date and time to generate the reference number.

    :return: A string of the current date and time in a specific format
    """
    return datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y%m%d%H%M%S%f")


def create_application(body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        tenant = identity['tenant']
        request_by_username = identity['request_by_username']
        request_by_uuid = identity['request_by_uuid']
        provider = identity['provider']
        try:
            application_type, target = body['target'].split('_')
        except Exception as e:
            logger.error(e)
            target = 'ntb'
            logger.info("==========================creating application with target NTB===========================")
            application_type = 'retail'
        internal_reference = generate_internal_reference()
        version_no = 1
        product_key = body.get('product_key')
        product_name = body.get('product_name', '')
        queue_code = "QAMEND"
        product_filter = {
            "product_key": product_key,
            "product_category": target
        }
        product = retrieve_product_helper(product_key=product_key, tenant=tenant)
        product_start_date = product.get("product_metadata", {}).get("start_date", None) #sample = "2025-08-22T11:29:27+05:30"
        product_end_date = product.get("product_metadata", {}).get("end_date", None)
        product_is_active = product.get("product_metadata", {}).get("status") == "ACTIVE"

        # if not product_is_active:
        #     raise StandardException(code='ER-0034', detail="Product is not active",
        #                             status_code=status.HTTP_400_BAD_REQUEST)
        # if product_start_date and product_end_date:
        #     logger.warning(f"start date : {product_start_date}, end: {product_end_date}")
        #     if datetime.now(pytz.timezone(TIME_STAMP)) <= datetime.strptime(product_start_date, "%Y-%m-%dT%H:%M:%S%z"):
        #         raise StandardException(code='ER-0034', detail="Product is not active",
        #                                 status_code=status.HTTP_400_BAD_REQUEST)
        #     if datetime.now(pytz.timezone(TIME_STAMP)) >= datetime.strptime(product_end_date, "%Y-%m-%dT%H:%M:%S%z"):
        #         raise StandardException(code='ER-0034', detail="Product has been expired",
        #                                 status_code=status.HTTP_400_BAD_REQUEST)

    
        selectables = {
            "process_id": "process_id",
        }

        filters = {
            "product_key": product_key,
            "mode": "add"
        }

        filter_paths = {
            "product_key": "conditions->>product_key",
            "mode": "conditions->>mode"
        }
        process_config = get_process_by_filters(
            selectables=selectables,
            filters=filters,
            filter_paths=filter_paths,
            tenant=identity.get("tenant")
        )
        if process_config:
            screen_id = process_config["process_id"]
        else:
            logger.exception("Process Config Not Found")
            screen_id = ''

        if product:
            product_name = product['product_name']
        else:
            product_name = None
        data_to_update = {
            "tenant": tenant,
            "internal_reference": internal_reference,
            "version_no": version_no,
            "external_reference": internal_reference,
            "create_by": request_by_username,
            "create_by_uuid": request_by_uuid,
            "create_by_provider": provider,
            "create_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "application_type": application_type,
            "customer_type": target,
            "onboarding_channel": "Staff",
            "product_name": product_name,
            'product_key': product_key,
            "primary_email_address": request_by_username,
            "queue_code": queue_code,
            "queue_name": QUEUE_NAME_MAPPINGS[queue_code],
            "file_upload_status": "N",
            "display_in_queue": "Y",
            "last_action": "CREATE",
            "last_action_performed_by": request_by_username,
            "last_action_performed_by_uuid": request_by_uuid,
            "last_action_by_provider": provider,
            "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "last_modified_by": request_by_username,
            "last_modified_by_uuid": request_by_uuid,
            "last_modified_by_provider": provider,
            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        }

        if application_type == 'joint':
            data_to_update.setdefault('additional_keys', {}).setdefault('queues', {})['amend'] = True
            data_to_update.setdefault('additional_keys', {}).setdefault('queues', {})['all'] = True

        if product_key == 'undefined':
            raise StandardException(code='ER-0034', detail=ERROR_MESSAGES['C001'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
        if target == 'ntb':
            if provider == NTB_PROVIDER_NAME:
                try:
                    if create_application_helper(data=data_to_update, identity=identity):
                        pass
                    else:
                        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                                status_code=status.HTTP_400_BAD_REQUEST)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C002'],
                                            status_code=status.HTTP_400_BAD_REQUEST)

            else:
                try:
                    if create_application_helper(data=data_to_update, identity=identity):
                        pass
                    else:
                        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                                status_code=status.HTTP_400_BAD_REQUEST)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                            status_code=status.HTTP_400_BAD_REQUEST)

        elif target == 'etb':
            if provider == NTB_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    if create_application_helper(data=data_to_update, identity=identity):
                        pass
                    else:
                        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                                status_code=status.HTTP_400_BAD_REQUEST)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C004'],
                                            status_code=status.HTTP_400_BAD_REQUEST)

            elif provider == AGENT_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    data_to_update['onboarding_channel'] = 'Agent'
                    if create_application_helper(data=data_to_update, identity=identity):
                        pass
                    else:
                        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                                status_code=status.HTTP_400_BAD_REQUEST)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C005'],
                                            status_code=status.HTTP_400_BAD_REQUEST)

            elif provider == INTERNAL_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    data_to_update['onboarding_channel'] = 'Staff'
                    del data_to_update['product_key']
                    del data_to_update['product_name']

                    if create_application_helper(data=data_to_update, identity=identity):
                        pass
                    else:
                        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C003'],
                                                status_code=status.HTTP_400_BAD_REQUEST)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C006'],
                                            status_code=status.HTTP_400_BAD_REQUEST)

            else:
                logger.exception("Invalid Provider (create_application_rt)")
                raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C007'],
                                        status_code=status.HTTP_400_BAD_REQUEST)
        else:
            logger.exception("Invalid Target (create_application_rt)")
            raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C008'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
        
        logger.info(f"Application created with internal reference: {internal_reference}")
        application_dict = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
        payload = get_onboard_payload_application_create(application_dict, {}, identity)
        logger.info(f"Payload for application create: {payload}")

        publish_onboard_event(data=payload, tenant=tenant)

        return {"internal_reference": internal_reference, "external_reference": internal_reference,
                "screen_id": screen_id}
    
    except StandardException as e:
        logger.exception(f"StandardException occurred (create_application) : UnHandled Exception : {e}")
        raise

    except ValidationError as e:
        # Handle Pydantic validation errors
        error_messages = [
            f"Field '{err['loc'][-1]}': {err['msg']}" for err in e.errors()
        ]
        full_message = "Validation Error(s): " + "; ".join(error_messages)
        logger.info(f"error is - {full_message}")
        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C009'], status_code=status.HTTP_400_BAD_REQUEST)

    except ValueError as e:
        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C010'], status_code=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred (create_application) : {e}")
        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C011'], status_code=status.HTTP_400_BAD_REQUEST)
