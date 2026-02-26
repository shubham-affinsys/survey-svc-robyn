# import json
# import logging
# from datetime import datetime
# import pytz
# from rest_framework import status
# from retail_onboarding.models import SingleCIFRT,RetailProductMapping,SingleCIFRTRoutingLog,SingleCIFRTApplicationLog
# from lib.exception_handling import StandardException
# from .trigger_accessory_apply import apply_for_new_card_from_flow, apply_for_cheque_book_from_flow
# from ..wrappers.dedup_api_wrapper import dedup_wrapper
# from ..wrappers.secondary_account_creation_wrapper import secondary_account_payload_wrapper
# from ...config.core_config import  TIME_STAMP,SOURCE_BRANCH
# from ....external_api.create_retail_cif_api import SUCCESS, FAILED
# from ..wrappers.create_agreement_wrapper import create_agreement_wrapper
# from ..wrappers.sms_api_wrapper import sms_api_wrapper
# from ..wrappers.retrieve_agreement_wrapper import retrieve_agreement_wrapper
# from ..wrappers.finalize_agreement_wrapper import finalize_agreement_wrapper
# from ...services.misc.get_full_name import full_name
# from ...tasks import send_onboard_email_for_customers_celery, send_onboard_sms_for_customers_celery, \
#     upload_files_to_nuxeo_by_application
# from ...utils import fetch_card_type
# from ..wrappers.stk_push_wrapper import stk_push_api_wrapper
# from ..wrappers.create_account_wrapper import create_account
# from ....accessory_extension.config.config import CHEQUE_BOOK
# from ....external_api.secondary_account_creation_api import create_secondary_account
# from ....external_api.utils.get_full_name import get_full_name
# from ..wrappers.update_account_status_activate import update_account_status_activate
# from ...email_templates.account_opening_successfull_email_template import send_email_template_account_successful
# from ...sms_templates.account_opening_success_sms_template import account_opening_success_sms_template

# logger = logging.getLogger(__name__)


# currency_mappings = {
#     "KES": 22,
#     "USD": 1,
#     "GBP": 4,
#     "EUR": 19,
#     "ZAR": 23
# }
# charges_mappings = {
#     "SAVINGS":1000.0,
#     "CURRENT":2000.0
# }

# def update_account_stk_push_etb(internal_reference,
#                                 version_no,
#                                 request_by_uuid,
#                                 request_by_username,
#                                 provider,
#                                 product_key,
#                                 tenant,
#                                 application_instance,
#                                 action_code,
#                                 session_id,
#                                 cif,
#                                 account_num1,
#                                 customer_type,
#                                 routing_entry,
#                                 condition):
    


#     logger.info(f"update account stk push trigger etb  input internal_reference : {internal_reference}")
#     logger.info(f"update account stk push trigger etb  input product_key : {product_key}")
#     logger.info(f"update account stk push trigger etb  input tenant : {tenant}")
#     try:
#         to_branch_code = routing_entry['to_branch_code']
#         to_role_code = routing_entry['to_role_code']

#         if to_branch_code == SOURCE_BRANCH:
#             logger.debug("to branch code is SOURCEBRANCH")
#             to_branch_code = application_instance['created_at_branch_code']
        
#         account_type = customer_data["secondary_personal_information"]["account_type"]["value"]["label"]
#         # application_instance_dict = SingleCIFRT.objects.filter(internal_reference=internal_reference,
#         #                                                        version_no=version_no).values().latest('version_no')
#         application_instance_dict = SingleCIFRT.objects.filter(internal_reference=internal_reference, tenant=tenant).values().first()
#         customer_data = json.loads(application_instance_dict['data'])
#         if customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"] == "":
#             product=customer_data["secondary_personal_information"]["product_type_agent"]["value"]["value"]
#         else:
#             product=customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"]

#         logger.info(f"product is ------{product}")
#         product_id = RetailProductMapping.objects.filter(product_key=product).values_list("scheme_code", flat=True).first()
#         retail_account_category=RetailProductMapping.objects.filter(product_key=product).values_list("retail_account_category", flat=True).first()
#         logger.info(f"retail_account_category : {retail_account_category}")
#         amount=charges_mappings.get(retail_account_category)
#         logger.info(f"amount : {amount}")
#         logger.info(f"the product id is -------------{product_id}")
#         external_reference = application_instance_dict['external_reference']
#         additional_data = json.loads(application_instance_dict['additional_data'])
#         if customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["value"] =="":
#             currencyDesc = customer_data["secondary_personal_information"]["prod_currency_agent"]["value"]["label"]
#         else:
#             currencyDesc = customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["label"]
#         logger.info(f"currencyDescription is ----{currencyDesc}")
#         currencyId = currency_mappings.get(currencyDesc, "Currency not found")
#         phone = customer_data["otp_verification"]["phone_number"]["value"]
#         phone_number=phone.removeprefix("+")
#         email_id = customer_data["otp_verification"]["email_id"]["value"]
#         first_name = customer_data["secondary_personal_information"]["first_name"]["value"]
#         middle_name = customer_data["secondary_personal_information"]["middle_name"]["value"]
#         last_name = customer_data["secondary_personal_information"]["last_name"]["value"]
#         logger.info(f"additional date -----{additional_data}")
    
#         currencyId = currency_mappings.get(currencyDesc, "Currency not found")
#         account_type = customer_data["secondary_personal_information"]["account_type"]["value"]["label"]


#         logger.info(f"customer_data : {customer_data}")
#         logger.info(f"additional_data : {additional_data}")
#         logger.info(f"application_instance_dict : {application_instance_dict}")

#         customerCDigit =additional_data['account_creation_result']['details']['customerCDigit']
#         customerId = additional_data['account_creation_result']['details']['customerId']
#         account_num1 = additional_data['account_creation_result']['details']['profitsAccountNumber']
#         # currencyDesc = customer_data["secondary_personal_information"]["prod_currency"]["value"]

#         if account_type == "Term Deposit":
#             logger.info(f"Account type is Term Deposit so skipping STK Push Trigger")
#         else:

#             if "stk_push_response" in additional_data and additional_data["stk_push_response"]["status"] == "Success":
#                 logger.info(f"stk push already initiated so skipping STK Push Trigger")
            
#             else:
#                 STK_PUSH_PAYLOAD={
#                     "amount": amount,
#                     "phoneNumber": phone_number,
#                     "accountReference": account_num1,
#                     "transactionDesc":f"DAO{account_num1}",
#                 }
#                 stk_push_response=stk_push_api_wrapper(data=STK_PUSH_PAYLOAD,
#                                                     tenant=tenant,
#                                                     internal_reference=internal_reference,
#                                                     external_reference=external_reference)
#                 if stk_push_response["status"] == "Success":
#                     logger.info(f"stk push api Success")
#                     additional_data["stk_push_response"] = stk_push_response
#                     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                         additional_data=json.dumps(additional_data)
#                     )
                    

#                 else:
#                     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                             present_at_branch_code=to_branch_code,
#                             role_code=to_role_code,
#                             queue_code='QEXCEPTION',
#                             queue_name='Pending STK Push Trigger',
#                             version_no=version_no,
#                             last_action=action_code,
#                             last_action_performed_by=request_by_username,
#                             last_action_by_provider=provider,
#                             last_action_performed_by_uuid=request_by_uuid,
#                             last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
#                         )
#                     SingleCIFRTRoutingLog.objects.create(internal_reference=internal_reference,
#                                                         version_no=version_no,
#                                                         tenant=tenant,
#                                                         route_dump=json.dumps(routing_entry),
#                                                         condition_dump=json.dumps(condition),
#                                                         performed_by=request_by_username,
#                                                         performed_by_provider=provider,
#                                                         performed_by_uuid=request_by_uuid,
#                                                         perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)))
                        
#                     SingleCIFRTApplicationLog.objects.create(internal_reference=internal_reference,
#                                                             version_no=version_no,
#                                                             tenant=tenant,
#                                                             event_name=action_code,
#                                                             action_performed_by=request_by_username,
#                                                             action_perform_provider=provider,
#                                                             action_performed_by_uuid=request_by_uuid,
#                                                             action_perform_timestamp=datetime.now(
#                                                             pytz.timezone(TIME_STAMP)))
                    
#                     raise StandardException(code='ER-1114', detail="STK Push failed, Please try again later",
#                                             status_code=status.HTTP_400_BAD_REQUEST)


#         update_account_status_payload = {
#             "customerIdCD":customerCDigit,
#             "customer_id":customerId,
#             "profitsAccountNumber":account_num1,
#             "profitsAccountCd":"0"
#         }
#         update_account_status_result=update_account_status_activate(data=update_account_status_payload,
#                                                                     tenant=tenant,
#                                                                     internal_reference=internal_reference,
#                                                                     external_reference=external_reference)
#         if update_account_status_result["status"] == "Success":
#             logger.info(f"update account status api Success")
#             additional_data["update_account_status_result"] = update_account_status_result
#             SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                 submit_by_uuid=request_by_uuid,
#                 submit_by=request_by_username,
#                 submit_by_provider=provider,
#                 submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                 additional_data=json.dumps(additional_data)
#             )
#             return {"status": "success", "result": {
#                 "message": f"Account Activated successfully and stk push initiated successfully",
#             }}

        
#         else:
                
#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                 present_at_branch_code=to_branch_code,
#                 role_code=to_role_code,
#                 queue_code='QEXCEPTION',
#                 queue_name='Pending Account Activation',
#                 version_no=version_no,
#                 last_action=action_code,
#                 last_action_performed_by=request_by_username,
#                 last_action_by_provider=provider,
#                 last_action_performed_by_uuid=request_by_uuid,
#                 last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
#             )
#                 SingleCIFRTRoutingLog.objects.create(internal_reference=internal_reference,
#                                                 version_no=version_no,
#                                                 tenant=tenant,
#                                                 route_dump=json.dumps(routing_entry),
#                                                 condition_dump=json.dumps(condition),
#                                                 performed_by=request_by_username,
#                                                 performed_by_provider=provider,
#                                                 performed_by_uuid=request_by_uuid,
#                                                 perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)))
            
#                 SingleCIFRTApplicationLog.objects.create(internal_reference=internal_reference,
#                                                     version_no=version_no,
#                                                     tenant=tenant,
#                                                     event_name=action_code,
#                                                     action_performed_by=request_by_username,
#                                                     action_perform_provider=provider,
#                                                     action_performed_by_uuid=request_by_uuid,
#                                                     action_perform_timestamp=datetime.now(
#                                                         pytz.timezone(TIME_STAMP)))
            
#                 raise StandardException(code='ER-1114', detail="Account Activation failed,Please try again later",
#                                     status_code=status.HTTP_400_BAD_REQUEST)

#     except StandardException as e:
#         logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
#         raise

#     except Exception as e:
#         logger.exception(f"Exception occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
