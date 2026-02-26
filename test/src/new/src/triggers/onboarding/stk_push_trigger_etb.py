import json
import logging
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.product_utils import retreive_product_helper
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from ...external_api.config.core_config import TIME_STAMP, SOURCE_BRANCH
from ...external_api.create_retail_cif_api import SUCCESS
from .submit_onboarding_etb import route_application
from ...wrappers.onboarding.wrappers import create_agreement_wrapper, retrieve_agreement_wrapper, \
    finalize_agreement_wrapper, sms_api_wrapper, stk_push_api_wrapper, create_account, \
    update_account_status_activate

logger = logging.getLogger(__name__)
currency_mappings = {
    "KES": 22,
    "USD": 1,
    "GBP": 4,
    "EUR": 19,
    "ZAR": 23
}
charges_mappings = {
    "SAVINGS": 1000.0,
    "CURRENT": 2000.0
}


def submit_application(headers: dict,
                       routing_payload: dict,
                       route_dump: dict,
                       application_dict: dict,
                       destination_attributes: dict,
                       additional_attributes: dict,
                       identity: dict,
                       query_params: dict,
                       comments: str = None):
    tenant = identity['tenant']
    internal_reference = application_dict.get('internal_reference')
    product_key = application_dict.get('product_key')
    version_no = application_dict.get('version_no')

    logger.info(f"update account stk push trigger etb  input internal_reference : {internal_reference}")
    logger.info(f"update account stk push trigger etb  input product_key : {product_key}")
    logger.info(f"update account stk push trigger etb  input tenant : {tenant}")

    try:
        to_branch_code= route_dump["destination_attributes"]["to_branch_code"]
        to_role_code = route_dump["destination_attributes"]['to_role_code']

        if to_branch_code == SOURCE_BRANCH:
            logger.debug("to branch code is SOURCEBRANCH")
            to_branch_code = application_dict['created_at_branch_code']

        customer_data = json.loads(application_dict['data'])

        if customer_data["product_type_staff"]["value"]["value"] == "":
            product = customer_data["product_type_agent"]["value"]["value"]
        else:
            product = customer_data["product_type_staff"]["value"]["value"]

        logger.info(f"product is ------{product}")
        product_details = retreive_product_helper(product_key=product_key, tenant=tenant)
        product_id = product_details.get("product_metadata", {}).get("scheme_code")
        retail_account_category = product_details.get("product_metadata", {}).get("retail_account_category")
        logger.info(f"retail_account_category : {retail_account_category}")

        amount = charges_mappings.get(retail_account_category)
        logger.info(f"amount : {amount}")
        logger.info(f"the product id is -------------{product_id}")

        external_reference = application_dict['external_reference']
        additional_data = json.loads(application_dict['additional_data'])
        if customer_data["prod_currency_staff"]["value"]["value"] == "":
            currencyDesc = customer_data["prod_currency_agent"]["value"]["label"]
        else:
            currencyDesc = customer_data["prod_currency_staff"]["value"]["label"]
        logger.info(f"currencyDescription is ----{currencyDesc}")
        currencyId = currency_mappings.get(currencyDesc, "Currency not found")
        phone = customer_data["phone_number"]["value"]
        phone_number = phone.removeprefix("+")

        account_type = customer_data["account_type"]["value"]["label"]
        logger.info(f"customer_data : {customer_data}")
        logger.info(f"additional_data : {additional_data}")
        logger.info(f"application_instance_dict : {application_dict}")

        customerCDigit = additional_data['account_creation_result']['details']['customerCDigit']
        customerId = additional_data['account_creation_result']['details']['customerId']
        account_num1 = additional_data['account_creation_result']['details']['profitsAccountNumber']

        if "update_account_status_result" in additional_data and additional_data["update_account_status_result"].get(
                "status") == SUCCESS:
            logger.info("update account status result was found")

        else:
            update_account_status_payload = {
                "customerIdCD": customerCDigit,
                "customer_id": customerId,
                "profitsAccountNumber": account_num1,
                "profitsAccountCd": "0"
            }
            update_account_status_result = update_account_status_activate(data=update_account_status_payload,
                                                                          tenant=tenant,
                                                                          internal_reference=internal_reference,
                                                                          external_reference=external_reference)

            if update_account_status_result["status"] == "Success":
                logger.info(f"update account status api Success")
                additional_data["update_account_status_result"] = update_account_status_result
                record_update = {
                    "internal_reference": internal_reference,
                    "additional_data": additional_data,
                    "tenant": identity['tenant'],
                    "version_no":  version_no,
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
                                                   change_summary=f'Account Status Update result'
                                                   )
                if response:
                    logger.info(f"Application updated successfully")
                else:
                    raise StandardException(code='ER-1114',
                                            detail="Cannot create an account currently, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)
            else:
                logger.info(f"update account status api failure")
                record_update = {
                    "internal_reference": internal_reference,
                    "additional_keys": {
                        "present_at_branch_code": to_branch_code,
                        "role_code": to_role_code,
                    },
                    "queue_name": "Pending Account Activation",
                    "queue_code": "QEXCEPTION",
                    "version_no": version_no,
                    "tenant": tenant,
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
                                                   change_summary=f'Account Status Update result'
                                                   )
                if response:
                    logger.info(f"Application updated successfully")
                else:
                    raise StandardException(code='ER-1114',
                                            detail="Cannot create an account currently, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)

        if account_type == "Term Deposit":
            logger.info(f"Account type is Term Deposit so skipping STK Push Trigger")

            return {"status": "success", "result": {
                "message": f"Account Activated successfully",
            }}
        else:
            STK_PUSH_PAYLOAD = {
                "amount": amount,
                "phoneNumber": phone_number,
                "accountReference": account_num1,
                "transactionDesc": f"DAO{account_num1}",
            }
            stk_push_response = stk_push_api_wrapper(data=STK_PUSH_PAYLOAD,
                                                     tenant=tenant,
                                                     internal_reference=internal_reference,
                                                     external_reference=external_reference)
            if stk_push_response["status"] == "Success":
                logger.info(f"stk push api Success")
                additional_data["stk_push_response"] = stk_push_response
                record_update = {
                    "tenant": identity['tenant'],
                    "version_no":  version_no,
                    "internal_reference": internal_reference,
                    "additional_data": additional_data,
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
                                                   change_summary=f'Account Status Update result'
                                                   )
                if response:
                    res =  {"stage": "FULL", "status": SUCCESS, "result": {
                        "message": f"Account Activated successfully and stk push initiated successfully",
                    }}
                    logger.info(f"CALLING THE ROUTE APPLICATION {res}")
                    return route_application(res=res, route_dump=route_dump, application_dict=application_dict,
                                             identity=identity, comments=comments)
                else:
                    raise StandardException(code='ER-1114',
                                            detail="Cannot create an account currently, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)
            else:
                logger.info(f"stk push api failure")
                record_update = {
                    "internal_reference": internal_reference,
                    "additional_keys": {
                        "present_at_branch_code": to_branch_code,
                        "role_code": to_role_code,
                    },
                    "queue_name": "Pending STK Push Trigger",
                    "queue_code": "QEXCEPTION",
                    "version_no": version_no,
                    "tenant": tenant,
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
                                                   change_summary=f'Account Status Update result'
                                                   )
                if response:
                    logger.info(f"Application updated successfully")
                    res = {"stage": "STK_PUSH_UPDATE", "status": "success", "result": {
                        "message": f"Congratulations! Account Created Successfully in Active State,Account number is {account_num1} and stk push failed",
                    }}
                    return route_application(res=res, route_dump=route_dump, application_dict=application_dict,
                                             identity=identity, comments=comments)

                else:
                    raise StandardException(code='ER-1114',
                                            detail="Cannot create an account currently, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)


    except StandardException as e:
        logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.exception(f"Exception occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
