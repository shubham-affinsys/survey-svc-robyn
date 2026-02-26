import json
import logging
from datetime import datetime
import pytz
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from onboarding.helpers.v1.product_utils import retreive_product_helper
from ...wrappers.onboarding.wrappers import create_agreement_wrapper, retrieve_agreement_wrapper, \
    finalize_agreement_wrapper, sms_api_wrapper, stk_push_api_wrapper, create_account, \
    update_account_status_activate
from ...external_api.config.core_config import TIME_STAMP
from ...utils.onboarding.email_templates import send_email_template_account_successful_term_deposit, \
    send_email_template_account_successful
from ...utils.onboarding.sms_templates import account_opening_success_sms_template
from ...external_api.create_retail_cif_api import SUCCESS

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
formatted_account_category_mapping = {
    "SAVINGS": "Savings",
    "CURRENT": "Current"
}
Term_deposit_product_mappings = {
    "RT086": "31202",
    "RT088": "31232",
    "RT090": "31231",
    "RT092": "31230",
    "RT094": "31204",
    "RT096": "31203",
    "RT098": "31201",
    "RT100": "31220",
    "RT102": "31222",
    "RT104": "31221",
    "RT085": "31202",
    "RT087": "31232",
    "RT089": "31231",
    "RT091": "31230",
    "RT093": "31204",
    "RT095": "31203",
    "RT097": "31201",
    "RT099": "31220",
    "RT101": "31222",
    "RT103": "31221",
}

inDbLnsInterestIdInterest_mapping = {
    "31715": "36000",
    "31310": "36000",
    "31130": "36000",
    "31131": "36000",
    "31132": "36000",
    "31105": "36000",
    "31400": "36000",
    "31200": "36000",
    "31730": "30089",
    "31731": "30089",
    "31732": "30089",
    "31808": "30089",
    "31810": "30080",
    "31703": "30089",
    "31718": "30089",
    "31521": "31700",
    "31705": "31700",
    "31600": "31700",
    "31531": "31700",
    "31202": "37000",
    "31232": "37000",
    "31231": "37000",
    "31230": "37000",
    "31204": "37000",
    "31203": "37000",
    "31201": "37000",
    "31220": "37000",
    "31222": "37000",
    "31221": "37000",
    "31710": "30089",
    "31720": "30080",
    "31300": "36000"
}
inCrnLnsInterestIdInterest_mapping = {
    "31715": "31715",
    "31310": "31108",
    "31130": "31130",
    "31131": "31130",
    "31132": "31130",
    "31105": "31105",
    "31400": "31400",
    "31200": "31200",
    "31730": "31716",
    "31731": "31716",
    "31732": "31716",
    "31808": "900",
    "31810": "900",
    "31703": "900",
    "31718": "900",
    "31521": "900",
    "31705": "900",
    "31600": "900",
    "31531": "900",
    "31202": "31202",
    "31232": "31204",
    "31231": "31204",
    "31230": "31204",
    "31204": "31204",
    "31203": "31203",
    "31201": "31201",
    "31220": "31201",
    "31222": "31201",
    "31221": "31201",
    "31710": "900",
    "31720": "900",
    "31300": "31300"
}

inDepositAccountDepositType_mapping = {
    "Savings": "1",
    "Current": "5",
    "Term Deposit": "2"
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
    customer_data = json.loads(application_dict['data'])

    logger.info(f"secondary_rt_submit_onboarding input internal_reference : {internal_reference}")
    logger.info(f"secondary_rt_submit_onboarding input product_key : {product_key}")
    logger.info(f"secondary_rt_submit_onboarding input tenant : {tenant}")

    try:
        product_details = retreive_product_helper(product_key=product_key, tenant=tenant)

        if customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"] == "":
            product = customer_data["secondary_personal_information"]["product_type_agent"]["value"]["value"]
        else:
            product = customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"]

        logger.info(f"product is ------{product}")

        account_type = customer_data["secondary_personal_information"]["account_type"]["value"]["label"]

        product_id = product_details.get("product_metadata", {}).get("scheme_code")
        retail_account_category = product_details.get("product_metadata", {}).get("retail_account_category")
        logger.info(f"retail_account_category : {retail_account_category}")
        amount = charges_mappings.get(retail_account_category)
        logger.info(f"amount : {amount}")
        logger.info(f"the product id is -------------{product_id}")

        external_reference = application_dict.get('external_reference')
        version_no = application_dict.get('version_no')
        branch_name = customer_data["secondary_personal_information"]["branch_selection"]["value"]["label"]
        manager_name = customer_data["secondary_personal_information"]["manager_name"]["value"]["label"]
        manager_email = customer_data["secondary_personal_information"]["manager_email"]["value"]["label"]

        logger.info(f"branch_name : {branch_name}")
        logger.info(f"manager_name : {manager_name}")
        logger.info(f"manager_email : {manager_email}")
        additional_data = json.loads(application_dict['additional_data'])
        if customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["value"] == "":
            currencyDesc = customer_data["secondary_personal_information"]["prod_currency_agent"]["value"]["label"]
        else:
            currencyDesc = customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["label"]

        logger.info(f"currencyDescription is ----{currencyDesc}")
        phone = customer_data["phone_number"]["value"]
        phone_number = phone.removeprefix("+")
        email_id = customer_data["email_id"]["value"]
        statement_preferences = customer_data["secondary_account_preferences"]["statement_preferences"]["value"][
            "value"]
        first_name = customer_data["secondary_personal_information"]["first_name"]["value"]
        middle_name = customer_data["secondary_personal_information"]["middle_name"]["value"]
        last_name = customer_data["secondary_personal_information"]["last_name"]["value"]
        logger.info(f"additional data -----{additional_data}")
        cdigit = additional_data["dedup_check_result"]["result"]["dedup_details"][0]["customerCDigit"]
        customerId = additional_data["dedup_check_result"]["result"]["dedup_details"][0]["customerCustId"]
        currencyId = currency_mappings.get(currencyDesc, "")

        record_update = {
            "additional_keys": {
                "cif": customerId
            },
            "tenant": identity['tenant'],
            "version_no":  version_no,
            "internal_reference": internal_reference,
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
                                           change_summary=f'Updated CIF'
                                           )

        if response:
            if account_type == "Current" and str(product_id) not in ["31521", "31705", "31600", "31531"]:
                if "finalize_agreement_result" in additional_data and additional_data["finalize_agreement_result"].get(
                        "status") == SUCCESS:
                    logger.info("All agreement results are found so skipping the agreement creation")

                else:
                    logger.info(f"Constructing payload for Create Agreement Request")
                    create_agreement_payload = {
                        "currency": currency_mappings.get(currencyDesc, "Currency not found"),
                        "customerCDigit": cdigit,
                        "customerId": customerId
                    }
                    logger.info(f"Constructed Payload is ---------- {create_agreement_payload}")
                    create_agreement_result = create_agreement_wrapper(data=create_agreement_payload,
                                                                       tenant=tenant,
                                                                       internal_reference=internal_reference,
                                                                       external_reference=external_reference,
                                                                       )
                    logger.info(f"Create Agreement Result is ---------{create_agreement_result}")
                    if create_agreement_result["status"] == SUCCESS:
                        logger.info(f"create agreement api Success")
                        create_agreement_response = {
                            "status": SUCCESS,
                            "agreementSN": create_agreement_result.get("agreementSN", ""),
                            "customerId": create_agreement_result.get("customerId", ""),
                            "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
                            "profitsAccountCd": create_agreement_result.get("profitsAccountCd", ""),
                            "profitsAccountAgrSn": create_agreement_result.get("profitsAccountAgrSn", ""),
                            "profitsAccountPrftSystem": create_agreement_result.get("profitsAccountPrftSystem", ""),
                            "profitsAccountProductId": create_agreement_result.get("profitsAccountProductId", "")
                        }
                        logger.info(
                            f"Create agreement Result constructed for additional data ---------{create_agreement_response}")
                        additional_data["create_agreement_result"] = create_agreement_response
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
                                                           change_summary=f'Create Agreement Result'
                                                           )
                        if response:
                            logger.info("Agreement created successfully")
                        else:
                            raise StandardException(code='ER-1114',
                                                    detail="Cannot create an account currently, Please try again later",
                                                    status_code=status.HTTP_400_BAD_REQUEST)

                        # RETREIVE AGREEMENT API CALLING

                        logger.info(f"Constructing payload for Retrieve Agreement Request")
                        retrieve_agreement_payload = {
                            "customerCDigit": cdigit,
                            "customerId": customerId,
                            "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
                            "profitsAccountCd": create_agreement_result.get("profitsAccountCd", "")
                        }
                        logger.info(f"Constructed Payload is ---------- {retrieve_agreement_payload}")
                        retrieve_agreement_result = retrieve_agreement_wrapper(data=retrieve_agreement_payload,
                                                                               tenant=tenant,
                                                                               internal_reference=internal_reference,
                                                                               external_reference=external_reference,
                                                                               )
                        logger.info(f"Retrieve Agreement Result is ---------{retrieve_agreement_result}")

                        if retrieve_agreement_result["status"] == SUCCESS:
                            logger.info(f"retrieve agreement api Success")
                            retrieve_agreement_response = {
                                "status": SUCCESS,
                                "agreementSN": retrieve_agreement_result.get("agreementSN", ""),
                                "outAgreementTmstamp": retrieve_agreement_result.get("outAgreementTmstamp", "")
                            }
                            logger.info(
                                f"Retrieve agreement Result constructed for additional data ---------{retrieve_agreement_response}")
                            additional_data["retrieve_agreement_result"] = retrieve_agreement_response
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
                                                               change_summary=f'Retrieve Agreement Result'
                                                               )
                            if response:
                                logger.info("Agreement retrieved successfully")
                            else:
                                raise StandardException(code='ER-1114',
                                                        detail="Cannot create an account currently, Please try again later",
                                                        status_code=status.HTTP_400_BAD_REQUEST)

                            # FINALIZE AGREEMENT API CALLING

                            logger.info(f"Constructing payload for Finalize Agreement Request")
                            finalize_agreement_payload = {
                                "customerCDigit": cdigit,
                                "customerId": customerId,
                                "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
                                "profitsAccountCd": create_agreement_result.get("profitsAccountCd", ""),
                                "outAgreementTmstamp": retrieve_agreement_result.get("outAgreementTmstamp", ""),
                                "currency": currency_mappings.get(currencyDesc, "")
                            }
                            logger.info(f"Constructed Payload is ---------- {finalize_agreement_payload}")
                            finalize_agreement_result = finalize_agreement_wrapper(data=finalize_agreement_payload,
                                                                                   tenant=tenant,
                                                                                   internal_reference=internal_reference,
                                                                                   external_reference=external_reference,
                                                                                   )
                            logger.info(f"Finalize Agreement Result is ---------{finalize_agreement_result}")
                            if finalize_agreement_result["status"] == SUCCESS:
                                logger.info(f"finalize agreement api Success")
                                finalize_agreement_response = {
                                    "status": SUCCESS,
                                    "agreementSN": finalize_agreement_result.get("agreementSN", ""),
                                    "profitsAccountNumber": finalize_agreement_result.get("profitsAccountNumber", ""),
                                    "profitsAccountCd": finalize_agreement_result.get("profitsAccountCD", "")
                                }
                                logger.info(
                                    f"Finalize agreement Result constructed for additional data ---------{finalize_agreement_response}")
                                additional_data["finalize_agreement_result"] = finalize_agreement_response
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
                                                                   change_summary=f'Finalize Agreement Result'
                                                                   )
                                if response:
                                    logger.info("Agreement finalized successfully")
                                else:
                                    raise StandardException(code='ER-1114',
                                                            detail="Cannot create an account currently, Please try again later",
                                                            status_code=status.HTTP_400_BAD_REQUEST)


                            else:
                                logger.info("Finalize Agreement API Failure")
                                raise StandardException(code='ER-1115',
                                                        detail="Cannot create a account currently, Please try again later",
                                                        status_code=status.HTTP_400_BAD_REQUEST)

                        else:
                            logger.info("Retrieve Agreement API Failure")
                            raise StandardException(code='ER-1115',
                                                    detail="Cannot create a account currently, Please try again later",
                                                    status_code=status.HTTP_400_BAD_REQUEST)

                    else:
                        logger.info("Create Agreement API Failure")
                        raise StandardException(code='ER-1115',
                                                detail="Cannot create a account currently, Please try again later",
                                                status_code=status.HTTP_400_BAD_REQUEST)
            if "account_creation_result" in additional_data and additional_data["account_creation_result"].get(
                    "status") == SUCCESS:
                logger.info("Account Creation Result was found")
            else:

                logger.info(f"Calling CBS API for Account Creation")
                logger.info(f"customer_data : {customer_data}")
                logger.info(f"additional_data : {additional_data}")
                logger.info(f"application_dict : {application_dict}")

                customerCDigit = cdigit
                productId = product_id
                currencyId = currency_mappings.get(currencyDesc, "")
                full_name = f"{first_name} {middle_name} {last_name}"
                if str(product_id) in ["31521", "31705", "31600", "31531"]:
                    profitsAccountCd = "0"
                else:
                    profitsAccountCd = additional_data.get("create_agreement_result", {}).get("profitsAccountCd",
                                                                                              "") if account_type == "Current" else "0"

                if str(product_id) in ["31521", "31705", "31600", "31531"]:
                    profitsAccountNumber = ""
                else:
                    profitsAccountNumber = additional_data.get("create_agreement_result", {}).get(
                        "profitsAccountNumber", "") if account_type == "Current" else ""
                inAccTypeGenericDetailSerialNum = "33000" if account_type == "Current" else "1"
                inAddExcesLimitLnsInterestIdInterest = "31700" if account_type == "Current" else "0"
                inCrnLnsInterestIdInterest = inCrnLnsInterestIdInterest_mapping.get(productId, "")
                inDbLnsInterestIdInterest = inDbLnsInterestIdInterest_mapping.get(productId, "")
                inCustCategGenericDetailSerialNum = "30022"
                inDepositAccountDepositType = inDepositAccountDepositType_mapping.get(account_type, "")
                inDepositAccountStatementIssFreq = statement_preferences

                create_account_payload = {
                    "customerCDigit": cdigit,
                    "customerId": customerId,
                    "currencyDesc": currencyDesc,
                    "productId": productId,
                    "currencyId": currencyId,
                    "customerFullname": full_name,
                    "profitsAccountCd": profitsAccountCd,
                    "profitsAccountNumber": profitsAccountNumber,
                    "inAccTypeGenericDetailSerialNum": inAccTypeGenericDetailSerialNum,
                    "inAddExcesLimitLnsInterestIdInterest": inAddExcesLimitLnsInterestIdInterest,
                    "inCrnLnsInterestIdInterest": inCrnLnsInterestIdInterest,
                    "inDbLnsInterestIdInterest": inDbLnsInterestIdInterest,
                    "inCustCategGenericDetailSerialNum": inCustCategGenericDetailSerialNum,
                    "inDepositAccountDepositType": inDepositAccountDepositType,
                    "inDepositAccountStatementIssFreq": inDepositAccountStatementIssFreq
                }
                output = create_account(data=create_account_payload,
                                        tenant=tenant,
                                        internal_reference=internal_reference,
                                        external_reference=external_reference)
                if output['status'] == "Success":
                    logger.info("***** CBS API call is successfully completed *******")
                    logger.info(f"output : {output}")

                    account_num1 = output["details"]["profitsAccountNumber"]
                    logger.info(f"Account Creation Successful")
                    additional_data["account_creation_result"] = output

                    kwargs = {
                        "ref": internal_reference,
                        "customer_name": full_name,
                        "account_number": account_num1,
                        "branch_name": branch_name,
                        "manager_name": manager_name,
                        "manager_email": manager_email,
                        "account_category": formatted_account_category_mapping.get(retail_account_category),
                        "amount": amount
                    }
                    sms_template_payload = {
                        "account_number": account_num1
                    }
                    success_sms_message = account_opening_success_sms_template(sms_template_payload)
                    sms_payload = {
                        "mobile_number": phone_number,
                        "message": success_sms_message
                    }

                    # sending acknowledgement email to customers
                    if account_type == "Term Deposit":
                        email_status = send_email_template_account_successful_term_deposit(email_address=email_id,
                                                                                           **kwargs)
                    else:
                        email_status = send_email_template_account_successful(email_address=email_id,
                                                                              **kwargs)
                    logger.info(f"Email Status : {email_status}")

                    # sending sms
                    sms_status = sms_api_wrapper(data=sms_payload,
                                                 tenant=tenant,
                                                 internal_reference=internal_reference,
                                                 external_reference=external_reference)
                    logger.info(f"SMS Status : {sms_status}")
                    if sms_status["status"] == "Success":
                        logger.info(f"SMS sent successfully")
                    else:
                        logger.info(f"SMS sent failed")

                    record_update = {
                        "internal_reference": internal_reference,
                        "additional_data": additional_data,
                        "additional_keys": {
                            "account_num1": account_num1
                        },
                        "tenant": identity['tenant'],
                        "version_no":  version_no,
                        "queue_code": application_dict["queue_code"],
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
                                                       change_summary=f'Account Creation result',
                                           comments=comments
                                                       )
                    if response:
                        logger.info("Account Creation result stored successfully")
                    else:
                        raise StandardException(code='ER-1114',
                                                detail="Cannot create an account currently, Please try again later",
                                                status_code=status.HTTP_400_BAD_REQUEST)


                else:
                    logger.warning(f"Account Creation Failure")
                    record_update = {
                        "internal_reference": internal_reference,
                        "last_action": "EDIT",
                        "tenant": identity['tenant'],
                        "version_no":  version_no,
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
                                                       change_summary=f'Account Creation result'
                                                       )
                    raise StandardException(code='ER-1114',
                                            detail="Cannot create an account currently, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)
                # ACCOUNT STATUS UPDATE NOW
            if "update_account_status_result" in additional_data and additional_data[
                "update_account_status_result"].get("status") == SUCCESS:
                logger.info("update account status result was found")
            else:
                if not account_num1:
                    account_num1 = additional_data["account_creation_result"]["details"]["profitsAccountNumber"]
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
                        logger.info("Account status update successfully")
                    else:
                        raise StandardException(code='ER-1114',
                                                detail="Cannot create an account currently, Please try again later",
                                                status_code=status.HTTP_400_BAD_REQUEST)
                else:
                    logger.warning(f"Account Status Update Failure")
                    record_update = {
                        "internal_reference": internal_reference,
                        "last_action": "EDIT",
                        "tenant": identity['tenant'],
                        "version_no":  version_no,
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
                    res = {"stage": "PARTIAL", "status": SUCCESS, "result": {
                        "message": f"Congratulations! Account Created Successfully,Account number is {account_num1} in blocked status",
                    }}
                    return route_application(res=res, route_dump=route_dump, application_dict=application_dict,identity=identity, comments=comments)

            if ("stk_push_response" in additional_data and additional_data["stk_push_response"].get(
                    "status") == "Success") or (account_type == "Term Deposit"):
                logger.info("stk push result was found or account type is term deposit")

                res = {"stage": "FULL", "status": SUCCESS, "result": {
                    "message": f"Congratulations! Account Created Successfully,Account number is {account_num1}",
                }}
                return route_application(res=res, route_dump=route_dump, application_dict=application_dict,identity=identity, comments=comments)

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
                        "internal_reference": internal_reference,
                        "tenant": identity['tenant'],
                        "version_no":  version_no,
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
                                                       change_summary=f'STK PUSH result'
                                                       )
                    if response:
                        logger.info("STK PUSH successfull")
                        res = {"stage": "FULL", "status": SUCCESS, "result": {
                            "message": f"Congratulations! Account Created Successfully,Account number is {account_num1}", }}
                        return route_application(res=res, route_dump=route_dump, application_dict=application_dict,identity=identity, comments=comments)
                    else:
                        raise StandardException(code='ER-1114',
                                                detail="Cannot create an account currently, Please try again later",
                                                status_code=status.HTTP_400_BAD_REQUEST)
                else:
                    logger.warning(f"STK PUSH Failure")
                    record_update = {
                        "internal_reference": internal_reference,
                        "last_action": "EDIT",
                        "tenant": identity['tenant'],
                        "version_no":  version_no,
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
                                                       change_summary=f'STK PUSH result'
                                                       )
                    res = {"stage": "STK_PUSH_UPDATE", "status": SUCCESS, "result": {
                        "message": f"Congratulations! Account Created Successfully in Active State,Account number is {account_num1} and stk push failed",
                    }}
                    return route_application(res=res, route_dump=route_dump, application_dict=application_dict,identity=identity, comments=comments)

        else:
            raise StandardException(code='ER-1114', detail="Cannot create an account currently, Please try again later",
                                    status_code=status.HTTP_400_BAD_REQUEST)

    except StandardException as e:
        logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.exception(f"Exception occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
    

def route_application(res: dict, route_dump: dict, application_dict: dict, identity: dict, comments: str = None):
    try:
        if res['status'] == SUCCESS and res['stage']=='FULL':
            logger.debug("Calling core banking from routing")
            version_no = application_dict.get('version_no')
            to_branch_code = route_dump["destination_attributes"]["to_branch_code"]
            to_role_code = route_dump["destination_attributes"]["to_role_code"]
            internal_reference = application_dict.get('internal_reference')
            record_update = {
                "internal_reference": internal_reference,
                "additional_keys": {
                    "present_at_branch_code": to_branch_code,
                    "role_code": to_role_code,
                },
                "queue_code": 'QSUCCESS',
                "queue_name": 'Completed',
                "last_action": "EDIT",
                "version_no": version_no,
                "tenant": identity['tenant'],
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
                                               change_summary=f'Applicatiom Completed Successfully',
                                           comments=comments
                                               )
            if response:
                logger.info("Application completed Successfully")
                result = res
            else:
                raise StandardException(code='ER-1114',
                                        detail="Cannot create an account currently, Please try again later",
                                        status_code=status.HTTP_400_BAD_REQUEST)
        elif res['status'] == SUCCESS and res['stage']=='STK_PUSH_UPDATE':
            version_no = application_dict.get('version_no')
            internal_reference = application_dict.get('internal_reference')
            to_branch_code= route_dump["destination_attributes"]["to_branch_code"]
            to_role_code = route_dump["destination_attributes"]["to_role_code"]
            record_update = {
                "internal_reference": internal_reference,
                "additional_keys": {
                    "present_at_branch_code": to_branch_code,
                    "role_code": to_role_code,
                },
                "queue_code": 'QEXCEPTION',
                "queue_name": 'Pending STK Push Trigger',
                "last_action": "EDIT",
                "version_no": version_no,
                "tenant": identity['tenant'],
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
                                               change_summary=f'Pending STK Push Trigger',
                                           comments=comments
                                               )
            if response:
                logger.info("STK PUSH successfull")
                result = res
            else:
                raise StandardException(code='ER-1114', detail="Cannot create an account currently, Please try again later", status_code=status.HTTP_400_BAD_REQUEST)
        else:
            version_no = application_dict.get('version_no')
            internal_reference = application_dict.get('internal_reference')
            to_branch_code= route_dump["destination_attributes"]["to_branch_code"]
            to_role_code = route_dump["destination_attributes"]["to_role_code"]
            record_update = {
                "internal_reference": internal_reference,
                "additional_keys": {
                    "present_at_branch_code": to_branch_code,
                    "role_code": to_role_code,
                },
                "queue_code": 'QEXCEPTION',
                "queue_name": 'Pending Account Activation',
                "last_action": "EDIT",
                "version_no": version_no,
                "tenant": identity['tenant'],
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
                                               change_summary=f'Pending ACCOUNT ACTIVATION'
                                               )
            if response:
                logger.info("STK PUSH successfull")
                result = res
            else:
                raise StandardException(code='ER-1114', detail="Cannot create an account currently, Please try again later", status_code=status.HTTP_400_BAD_REQUEST)
        return result
    
    except StandardException as e:
        logger.exception(f"StandardException occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
        raise

    except Exception as e:
        logger.exception(f"Exception occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
    



