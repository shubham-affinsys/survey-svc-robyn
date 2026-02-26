import logging
import pytz
from datetime import datetime
from .agreement_for_subapp import create_agreement_for_subapp
from .retrieve_subapps import retrieve_respective_subapps
from rest_framework import status
from lib.exception_handling import StandardException
from ...external_api.config.constants import SUCCESS, FAILED,currency_mappings,charges_mappings,formatted_account_category_mapping,inDbLnsInterestIdInterest_mapping,inCrnLnsInterestIdInterest_mapping
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication, edit_subapplication_helper
from ...external_api.config.core_config import TIME_STAMP
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from ...wrappers.onboarding.wrappers.create_account_wrapper import create_account
from ...wrappers.onboarding.wrappers.sms_api_wrapper import sms_api_wrapper
from ...utils.onboarding.email_templates.account_opening_successfull_email_template import (
    send_email_template_account_successful,
)
from ...utils.onboarding.sms_templates.account_opening_success_sms_template import (
    account_opening_success_sms_template,
)

logger = logging.getLogger(__name__)


def process_secondary_products(
        application_dict: dict,
        additional_data: dict,
        identity: dict,
        customer_name: str,
        metadata: dict
        ) -> dict:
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

    subapps = retrieve_respective_subapps(parent_ref=application_dict.get("internal_reference", ""),
                                          tenant=tenant,
                                          selectables=selectables)

    processing_results = {
        "total_subapps": len(subapps),
        "successful": 0,
        "failed": 0,
        "errors": []
    }

    if len(subapps):
        #currency can be fetched from common_data.prod_currency in subapp.
        for subapp in subapps:
            internal_reference = subapp.get("internal_reference")
            logger.info(f"Processing subapp with internal_reference: {internal_reference}")
            
            try:
                product = retrieve_product_helper(product_key=subapp.get("product_key", ""), tenant = tenant)
                prod_currency = subapp.get("common_data", {}).get("prod_currency", "")
                currencyId = currency_mappings.get(prod_currency, "")
                retail_account_category = product.get("product_metadata", {}).get("retail_account_category")
                cDigit = additional_data.get("create_customer_result", {}).get("cdigit", "")
                customerId= additional_data.get("create_customer_result", {}).get("customerId", "")

                version_no = subapp.get('version_no')
                external_reference = subapp.get("external_reference")
                additional_subapp_data = subapp.get('additional_data')
                amount = charges_mappings.get(retail_account_category)
                product_id = product.get("product_metadata", {}).get("scheme_code", "")

                # Process agreement for CURRENT accounts (excluding specific product IDs)
                if retail_account_category == "CURRENT" and str(product_id) not in [
                    "31521",
                    "31705",
                    "31600",
                    "31531",
                ]:
                    if (
                        "finalize_agreement_result" in additional_subapp_data
                        and additional_subapp_data["finalize_agreement_result"].get("status")
                        == SUCCESS
                    ):
                        logger.info(
                            f"Agreement results already found for {internal_reference}, skipping agreement creation"
                        )
                    else:
                        try:
                            res = create_agreement_for_subapp(
                                internal_reference=internal_reference, 
                                external_reference=external_reference,
                                currencyId=currencyId,
                                customerCDigit=cDigit, 
                                customerId=customerId, 
                                additional_data=additional_subapp_data, 
                                tenant=tenant
                            )
                            
                            # Update subapp based on agreement result
                            if res['status'] == SUCCESS:
                                additional_subapp_data = res['additional_data']
                                queue_status = "Pending"
                            else:
                                queue_status = "Failure"
                                
                            record_update = {
                                "internal_reference": internal_reference,
                                "additional_data": additional_subapp_data,
                                "tenant": identity["tenant"],
                                "version_no": version_no,
                                "queue_name": queue_status,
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
                                change_summary=f"Create Agreement Result",
                            )

                            if response:
                                logger.info(f"Agreement result stored successfully for {internal_reference}")
                            else:
                                logger.warning(f"Agreement done but result not stored for {internal_reference}")
                                
                            # If agreement failed, mark this subapp as failed and continue to next
                            if res['status'] != SUCCESS:
                                logger.error(f"Agreement creation failed for {internal_reference}")
                                processing_results["failed"] += 1
                                processing_results["errors"].append(f"Agreement creation failed for {internal_reference}")
                                continue
                                
                        except Exception as agreement_error:
                            logger.error(f"Exception during agreement creation for {internal_reference}: {agreement_error}")
                            # Mark subapp as failed and continue
                            mark_subapp_as_failed(internal_reference, version_no, identity, f"Agreement creation error: {str(agreement_error)}")
                            processing_results["failed"] += 1
                            processing_results["errors"].append(f"Agreement creation exception for {internal_reference}: {str(agreement_error)}")
                            continue

                # Determine account parameters based on product type
                if str(product_id) in ["31521", "31705", "31600", "31531"]:
                    profitsAccountCd = "0"
                    profitsAccountNumber = ""
                else:
                    profitsAccountCd = (
                        "0"
                        if retail_account_category == "SAVINGS"
                        else additional_subapp_data.get("create_agreement_result", {}).get(
                            "profitsAccountCd", ""
                        )
                    )
                    profitsAccountNumber = (
                        ""
                        if retail_account_category == "SAVINGS"
                        else additional_subapp_data.get("create_agreement_result", {}).get(
                            "profitsAccountNumber", ""
                        )
                    )

                inAccTypeGenericDetailSerialNum = (
                    "1" if retail_account_category == "SAVINGS" else "33000"
                )
                inAddExcesLimitLnsInterestIdInterest = (
                    "0" if retail_account_category == "SAVINGS" else "31700"
                )
                inCrnLnsInterestIdInterest = inCrnLnsInterestIdInterest_mapping.get(
                    product_id, ""
                )
                inDbLnsInterestIdInterest = inDbLnsInterestIdInterest_mapping.get(
                    product_id, ""
                )
                inCustCategGenericDetailSerialNum = "30022"
                inDepositAccountDepositType = (
                    "1" if retail_account_category == "SAVINGS" else "5"
                )
                inDepositAccountStatementIssFreq = subapp.get("additional_keys", {}).get("statement_preferences", "")

                create_account_payload = {
                    "customerCDigit": additional_data.get("create_customer_result", {}).get(
                        "cdigit", ""
                    ),
                    "customerId": additional_data.get("create_customer_result", {}).get(
                        "customerId", ""
                    ),
                    "currencyDesc": prod_currency,
                    "productId": product_id,
                    "currencyId": currencyId,
                    "customerFullname": customer_name,
                    "profitsAccountCd": profitsAccountCd,
                    "profitsAccountNumber": profitsAccountNumber,
                    "inAccTypeGenericDetailSerialNum": inAccTypeGenericDetailSerialNum,
                    "inAddExcesLimitLnsInterestIdInterest": inAddExcesLimitLnsInterestIdInterest,
                    "inCrnLnsInterestIdInterest": inCrnLnsInterestIdInterest,
                    "inDbLnsInterestIdInterest": inDbLnsInterestIdInterest,
                    "inCustCategGenericDetailSerialNum": inCustCategGenericDetailSerialNum,
                    "inDepositAccountDepositType": inDepositAccountDepositType,
                    "inDepositAccountStatementIssFreq": inDepositAccountStatementIssFreq,
                }

                logger.info(f"CREATE ACCOUNT PAYLOAD for {internal_reference}: {create_account_payload}")
                
                try:
                    output = create_account(
                        data=create_account_payload,
                        tenant=tenant,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                    )

                    if output["status"] == "Success":
                        logger.info(f"CBS API call successfully completed for {internal_reference}")
                        logger.info(f"output: {output}")

                        account_num1 = output["details"]["profitsAccountNumber"]
                        logger.info(f"Account Creation Successful for {internal_reference}")
                        additional_subapp_data["account_creation_result"] = output

                        # Prepare email and SMS data
                        kwargs = {
                            "ref": internal_reference,
                            "customer_name": customer_name,
                            "account_number": account_num1,
                            "branch_name": metadata['branch_name'],
                            "manager_name": metadata['manager_name'],
                            "manager_email": metadata['manager_email'],
                            "account_category": formatted_account_category_mapping.get(
                                retail_account_category
                            ),
                            "amount": amount,
                        }

                        sms_template_payload = {"account_number": account_num1}
                        success_sms_message = account_opening_success_sms_template(
                            sms_template_payload
                        )
                        sms_payload = {
                            "mobile_number": metadata['phone_number'],
                            "message": success_sms_message,
                        }

                        # Send email and SMS (don't fail the entire process if these fail)
                        try:
                            email_status = send_email_template_account_successful(
                                email_address=metadata['email_id'], **kwargs
                            )
                            logger.info(f"Email Status for {internal_reference}: {email_status}")
                        except Exception as email_error:
                            logger.error(f"Email sending failed for {internal_reference}: {email_error}")

                        try:
                            sms_status = sms_api_wrapper(
                                data=sms_payload,
                                tenant=tenant,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                            )
                            logger.info(f"SMS Status for {internal_reference}: {sms_status}")

                            if sms_status["status"] == "Success":
                                logger.info(f"SMS sent successfully for {internal_reference}")
                            else:
                                logger.info(f"SMS sending failed for {internal_reference}")
                        except Exception as sms_error:
                            logger.error(f"SMS sending failed for {internal_reference}: {sms_error}")

                        # Update subapp as completed
                        record_update = {
                            "internal_reference": internal_reference,
                            "additional_data": additional_subapp_data,
                            "additional_keys": {"account_num1": account_num1},
                            "tenant": identity["tenant"],
                            "version_no": version_no,
                            "queue_name": "Completed",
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
                                change_summary=f"Create Account Result",
                            )
                        if response:
                            logger.info(f"Account Creation result stored successfully for {internal_reference}")
                            processing_results["successful"] += 1
                        else:
                            logger.warning(f"Account created but result not stored for {internal_reference}")
                            processing_results["successful"] += 1  # Still count as successful since account was created
                        
                    else:
                        logger.warning(f"Account Creation Failure for {internal_reference}")
                        mark_subapp_as_failed(internal_reference, version_no, identity, "Account Creation Failed")
                        processing_results["failed"] += 1
                        processing_results["errors"].append(f"Account creation failed for {internal_reference}")
                        
                except Exception as account_error:
                    logger.error(f"Exception during account creation for {internal_reference}: {account_error}")
                    mark_subapp_as_failed(internal_reference, version_no, identity, f"Account creation error: {str(account_error)}")
                    processing_results["failed"] += 1
                    processing_results["errors"].append(f"Account creation exception for {internal_reference}: {str(account_error)}")

            except Exception as subapp_error:
                logger.error(f"Unexpected error processing subapp {internal_reference}: {subapp_error}")
                try:
                    mark_subapp_as_failed(internal_reference, subapp.get('version_no'), identity, f"Processing error: {str(subapp_error)}")
                except Exception as mark_failed_error:
                    logger.error(f"Failed to mark subapp {internal_reference} as failed: {mark_failed_error}")
                
                processing_results["failed"] += 1
                processing_results["errors"].append(f"Processing error for {internal_reference}: {str(subapp_error)}")
                # Continue to next subapp

    logger.info(f"Processing completed Total: {processing_results['total_subapps']}, "
                f"Successful: {processing_results['successful']}, "
                f"Failed: {processing_results['failed']}")
    
    if processing_results["errors"]:
        logger.error(f"Errors encountered: {processing_results['errors']}")

    return processing_results


def mark_subapp_as_failed(internal_reference: str, version_no: int, identity: dict, error_message: str):
    """Helper method to mark a subapp as failed"""
    try:
        record_update = {
            "internal_reference": internal_reference,
            "last_action": "EDIT",
            "tenant": identity["tenant"],
            "version_no": version_no,
            "queue_name": "Failed",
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
            change_summary=f"Marking as failed: {error_message}",
        )
        
        if response:
            logger.info(f"Successfully marked {internal_reference} as failed")
        else:
            logger.error(f"Failed to update status for {internal_reference}")
            
    except Exception as e:
        logger.error(f"Error marking subapp {internal_reference} as failed: {e}")