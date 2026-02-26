import json
import logging
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from onboarding.helpers.v1.subapplication_utils import edit_subapplication_helper
from onboarding.helpers.v1.subapplication_utils import construct_subapplication_query_with_advanced_filters
from onboarding.helpers.v1.subapplication_utils import filter_subapplication_data_by_statement
from ...external_api.create_retail_cif_api import SUCCESS
from ...external_api.config.core_config import TIME_STAMP, SOURCE_BRANCH
from ...external_api.config.constants import QUEUE_NAME_MAPPINGS, READABLE_QUEUE_CODES
from ...wrappers.onboarding.wrappers import update_account_status_activate

logger = logging.getLogger(__name__)


def mark_subapp_activation_failed(internal_reference: str, version_no: int, identity: dict, error_message: str):
    """Helper method to mark a subapp activation as failed"""
    try:
        record_update = {
            "internal_reference": internal_reference,
            "last_action": "EDIT",
            "tenant": identity["tenant"],
            "version_no": version_no,
            "queue_name": "activation failed",
            "last_action_performed_by": identity["request_by_username"],
            "last_action_by_provider": identity["provider"],
            "last_action_performed_by_uuid": identity["request_by_uuid"],
            "last_action_perform_timestamp": datetime.now(
                pytz.timezone(TIME_STAMP)
            ),
            "last_modified_by_uuid": identity["request_by_uuid"],
            "last_modified_by": identity["request_by_username"],
            "last_modified_by_provider": identity["provider"],
            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        }
        response = edit_subapplication_helper(
            data=record_update,
            identity=identity,
            action="EDIT",
            change_summary=f"Activation failed: {error_message}",
        )
        if response:
            logger.info(f"Marked {internal_reference} as activation failed")
        else:
            logger.error(f"Failed to update activation status for {internal_reference}")
    except Exception as e:
        logger.error(f"Error marking subapp {internal_reference} as activation failed: {e}")


def activate_subapps_for_me(parent_ref: str, identity: dict, application_dict: dict, additional_data: dict):
    tenant = identity['tenant']
    selectables = {
        "internal_reference": "internal_reference",
        "external_reference": "external_reference",
        "product_name": "product_name",
        "version_no": "version_no",
        "additional_data": "additional_data",
        "product_key": "product_key",
        "last_modified": "last_action_perform_timestamp",
        "customer_name": "additional_keys->>customer_name",
        "created_by": "create_by",
        "parent_ref": "parent_reference",
        "common_data": "common_data",
        "queue_code": "queue_code",
        "additional_keys": "additional_keys",
        "application_status": "queue_name",
        "cif": "additional_keys->>cif",
        "account_number": "additional_keys->>account_num1"
    }
    filters = {
        "parent_reference": application_dict.get("internal_reference", ""),
        "status": "Completed",
        "tenant": tenant
    }
    filter_paths = {
        "parent_reference": "parent_reference",
        "tenant": "tenant",
        "status": "queue_name"
    }

    a = construct_subapplication_query_with_advanced_filters(selectables=selectables,
                                                             filters=filters,
                                                             filter_paths=filter_paths,
                                                             )
    subapps = filter_subapplication_data_by_statement(a, tenant)

    processing_results = {
        "total_subapps": len(subapps),
        "successful": 0,
        "failed": 0,
        "errors": []
    }

    if len(subapps):
        for subapp in subapps:
            internal_reference = subapp.get("internal_reference")
            external_reference = subapp.get("external_reference")
            version_no = subapp.get("version_no")
            logger.info(f"Processing subapp with internal_reference: {internal_reference}")

            try:
                additional_subapp_data = subapp.get("additional_data", {})
                customerCDigit = additional_subapp_data["account_creation_result"]["details"][
                    "customerCDigit"
                ]
                customerId = additional_subapp_data["account_creation_result"]["details"]["customerId"]
                account_num1 = additional_subapp_data["account_creation_result"]["details"][
                    "profitsAccountNumber"
                ]

                if "update_account_status_result" in additional_subapp_data and additional_subapp_data[
                    "update_account_status_result"].get(
                        "status") == SUCCESS:
                    logger.info("update account status result was found")
                    processing_results['successful'] += 1
                else:
                    update_account_status_payload = {
                        "customerIdCD": customerCDigit,
                        "customer_id": customerId,
                        "profitsAccountNumber": account_num1,
                        "profitsAccountCd": "0",
                    }

                    update_account_status_result = update_account_status_activate(
                        data=update_account_status_payload,
                        tenant=tenant,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                    )

                    if update_account_status_result["status"] == "Success":
                        logger.info(f"update account status api Success")
                        additional_subapp_data["update_account_status_result"] = (
                            update_account_status_result
                        )
                        record_update = {
                            "tenant": identity["tenant"],
                            "version_no": version_no,
                            "internal_reference": internal_reference,
                            "additional_data": additional_data,
                            "last_action": "EDIT",
                            "last_action_performed_by": identity["request_by_username"],
                            "last_action_by_provider": identity["provider"],
                            "last_action_performed_by_uuid": identity["request_by_uuid"],
                            "last_action_perform_timestamp": datetime.now(
                                pytz.timezone(TIME_STAMP)
                            ),
                            "last_modified_by_uuid": identity["request_by_uuid"],
                            "last_modified_by": identity["request_by_username"],
                            "last_modified_by_provider": identity["provider"],
                            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        }
                        response = edit_subapplication_helper(
                            data=record_update,
                            identity=identity,
                            action="EDIT",
                            change_summary=f"Account Status Update result",
                        )
                        if response:
                            logger.info(f"Application updated successfully")
                            processing_results['successful'] += 1
                        else:
                            logger.error(f"Failed to update application for {internal_reference}")
                            mark_subapp_activation_failed(internal_reference, version_no, identity,
                                                          "Cannot Activate an account currently, Please try again later")
                            processing_results['failed'] += 1
                            processing_results['errors'].append(f"Activation failed for {internal_reference}")
                            continue
                    else:
                        logger.info(f"update account status api failure")
                        mark_subapp_activation_failed(internal_reference, version_no, identity,
                                                      "Cannot Activate an account currently, Please try again later")
                        processing_results['failed'] += 1
                        processing_results['errors'].append(f"Activation failed for {internal_reference}")
                        continue

            except Exception as e:
                logger.error(f"Exception during activation for {internal_reference}: {e}")
                mark_subapp_activation_failed(internal_reference, version_no, identity, str(e))
                processing_results['failed'] += 1
                processing_results['errors'].append(f"Activation exception for {internal_reference}: {str(e)}")
                continue

    logger.info(f"Activation completed Total: {processing_results['total_subapps']}, "
                f"Successful: {processing_results['successful']}, "
                f"Failed: {processing_results['failed']}")
    if processing_results["errors"]:
        logger.error(f"Errors encountered: {processing_results['errors']}")
    return processing_results
