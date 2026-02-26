from datetime import datetime
import pytz
from onboarding.helpers.v1.subapplication_utils import create_subapplication_helper
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from onboarding.helpers.v1.application_utils import get_application_latest_version
import logging
from pydantic import ValidationError

logger = logging.getLogger(__name__)
TIME_STAMP = 'Africa/Malabo'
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


def create_subapplication(body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        tenant = identity['tenant']
        request_by_username = identity['request_by_username']
        request_by_uuid = identity['request_by_uuid']
        provider = identity['provider']

        internal_reference = generate_internal_reference()
        common_data = body.get("common_data", {})

        target = body['target']
        logger.info(body)
        application_type = body['application_type']
        version_no = 1
        product_key = body.get('product_key', '')
        product = retrieve_product_helper(product_key=product_key, tenant=tenant)
        product_name = product.get("product_name")
        product_currency = body.get("additional_keys", {}).get("diaspora_currency", "") or product.get("product_metadata", {}).get("account_currency")
        parent_reference = body.get("parent_reference")
        onboarding_channel = body.get("onboarding_channel",'Staff')
        parent_version_no = get_application_latest_version(internal_reference=parent_reference, tenant=tenant)
        common_data['prod_currency'] = product_currency
        data_to_update = {
            "tenant": tenant,
            "internal_reference": internal_reference,
            "parent_version": parent_version_no,
            "parent_reference": parent_reference,
            "common_data": common_data,
            "additional_keys": body.get("additional_keys", {}),
            "version_no": version_no,
            "external_reference": internal_reference,
            "create_by": request_by_username,
            "create_by_uuid": request_by_uuid,
            "create_by_provider": provider,
            "create_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
            "application_type": application_type,
            "customer_type": target,
            "onboarding_channel": onboarding_channel,
            "product_name": product_name,
            "product_key": product_key,
            "queue_code": body.get("queue_code", "SUBAPPLICATIONS"),
            "queue_name": body.get("queue_name", "Pending"),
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
        print("====================", data_to_update)
        if target == 'ntb':
            if provider == NTB_PROVIDER_NAME:
                try:
                    create_subapplication_helper(data=data_to_update, identity=identity)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise RuntimeError("Unexpected error during application insert") from e

            else:
                try:
                    create_subapplication_helper(data=data_to_update, identity=identity)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise RuntimeError("Unexpected error during application insert") from e

        elif target == 'etb':
            if provider == NTB_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    create_subapplication_helper(data=data_to_update, identity=identity)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise RuntimeError("Unexpected error during application insert") from e

            elif provider == AGENT_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    data_to_update['onboarding_channel'] = 'Agent'
                    # del data_to_update['primary_contact_number']
                    # del data_to_update['primary_email_address']
                    create_subapplication_helper(data=data_to_update, identity=identity)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise RuntimeError("Unexpected error during application insert") from e

            elif provider == INTERNAL_PROVIDER_NAME:
                try:
                    data_to_update['customer_type'] = 'etb'
                    data_to_update['onboarding_channel'] = 'Staff'
                    # del data_to_update['primary_contact_number']
                    # del data_to_update['primary_email_address']
                    create_subapplication_helper(data=data_to_update, identity=identity)
                except Exception as e:
                    logger.exception(f"Failed to Create Application")
                    raise RuntimeError("Unexpected error during application insert") from e

            else:
                logger.exception("Invalid Provider (create_application_rt)")
                raise ValueError("Need to Change")
        else:
            logger.exception("Invalid Target (create_application_rt)")
            raise ValueError("Invalid Target")

        return {"internal_reference": internal_reference, "external_reference": internal_reference}

    except ValidationError as e:
        # Handle Pydantic validation errors
        error_messages = [
            f"Field '{err['loc'][-1]}': {err['msg']}" for err in e.errors()
        ]
        full_message = "Validation Error(s): " + "; ".join(error_messages)
        raise ValueError(full_message)

    except ValueError as e:
        raise

    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred (create_application) : {e}")
        raise ValueError("Need to Change")
