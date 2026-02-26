# import json
# import logging
# from datetime import datetime
# import pytz
# from django.conf import settings
# from rest_framework import status
# from retail_onboarding.models import SingleCIFRT
# from retail_onboarding.models import SingleCIFRT,RetailProductMapping,SingleCIFRTRoutingLog,SingleCIFRTApplicationLog
# from lib.exception_handling import StandardException
# from ..wrappers.stk_push_wrapper import stk_push_api_wrapper
# from ..wrappers.update_account_status_activate import update_account_status_activate
# from ...ser import TIME_STAMP,SOURCE_BRANCH
# from ...services.misc.get_full_name import full_name
# from ...services.retail.rt_push_files_to_server import file_upload , file_upload_test
# from ...email_templates.account_opening_successfull_email_template import send_email_template_account_successful
# from ...sms_templates.account_opening_success_sms_template import account_opening_success_sms_template
# from ...utils import fetch_card_type
# from ....accessory_extension.config.config import CHEQUE_BOOK
# from ....external_api.create_retail_cif_api import create_retail_cif
# from ....external_api.create_retail_cif_api import SUCCESS, FAILED
# from ....external_api.utils.get_full_name import get_full_name


# logger = logging.getLogger(__name__)


# # Steps for calling CBS
# # 0 Call Dedup Check so that before submission verify ntb/etb status
# # 1 > Construct Payload for CIF Creation
# # 2 > Check for Card Request Flag
# # 3 > if yes call accessory API
# # 4 > Trigger Email for Customers (Record the Email sent status under additional data and update)
# # 5 > Trigger SMS for Customers (Record the SMS sent status under additional data and update) (Celery Task /
# # different Thread)
# # 6 > Trigger DMS File Upload (Triggering of file upload in a celery task) if required
# # 7 >  Call download application api in celery to update the picsum pdf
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

# def update_account_stk_push_ntb(internal_reference,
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
    
#     logger.info(f"update account stk push trigger ntb  input internal_reference : {internal_reference}")
#     logger.info(f"update account stk push trigger ntb  input product_key : {product_key}")
#     logger.info(f"update account stk push trigger ntb input tenant : {tenant}")
#     try:
#         to_branch_code = routing_entry['to_branch_code']

#         to_role_code = routing_entry['to_role_code']

#         if to_branch_code == SOURCE_BRANCH:
#             logger.debug("to branch code is SOURCEBRANCH")
#             to_branch_code = application_instance['created_at_branch_code']

#         application_instance_dict = SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                                                version_no=version_no).values().latest('version_no')
        
#         currency = RetailProductMapping.objects.filter(product_key=product_key).values_list("account_currency", flat=True).first()
#         product_id = RetailProductMapping.objects.filter(product_key=product_key).values_list("scheme_code", flat=True).first()
#         retail_account_category=RetailProductMapping.objects.filter(product_key=product_key).values_list("retail_account_category", flat=True).first()
#         logger.info(f"retail_account_category : {retail_account_category}")
#         amount=charges_mappings.get(retail_account_category)
#         logger.info(f"amount : {amount}")
#         logger.info(f"the product id is -------------{product_id}")
#         external_reference = application_instance_dict['external_reference']
#         version_no = application_instance_dict['version_no']
#         customer_data = json.loads(application_instance_dict['data'])
  

#         additional_data = json.loads(application_instance_dict['additional_data'])
#         if customer_data["personal_information"]["prod_currency"]["value"] == "":
#             currencyDesc = customer_data["personal_information"]["prod_currency_diaspora"]["value"]["label"]
#         else:
#             currencyDesc = customer_data["personal_information"]["prod_currency"]["value"]
#         logger.info(f"currency ----{currencyDesc}")
#         phone = customer_data["otp_verification"]["phone_number"]["value"]
#         phone_number=phone.removeprefix("+")

        
       
#         logger.info(f"account creation data: {additional_data['account_creation_result']}")
#         customerCDigit =additional_data['account_creation_result']['details']['customerCDigit']
#         customerId = additional_data['account_creation_result']['details']['customerId']
#         account_num1 = additional_data['account_creation_result']['details']['profitsAccountNumber']


#         if "stk_push_response" in additional_data and additional_data["stk_push_response"]["status"] == "Success":
#             logger.info(f"stk push already initiated")

#         else:
#             STK_PUSH_PAYLOAD={
#                 "amount": amount,
#                 "phoneNumber": phone_number,
#                 "accountReference": account_num1,
#                 "transactionDesc":f"DAO{account_num1}",
#             }
#             stk_push_response=stk_push_api_wrapper(data=STK_PUSH_PAYLOAD,
#                                                 tenant=tenant,
#                                                 internal_reference=internal_reference,
#                                                 external_reference=external_reference)
#             if stk_push_response["status"] == "Success":
#                 logger.info(f"stk push api Success")
#                 additional_data["stk_push_response"] = stk_push_response
#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     additional_data=json.dumps(additional_data)
#                 )
                

#             else:

#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                         present_at_branch_code=to_branch_code,
#                         role_code=to_role_code,
#                         queue_code='QEXCEPTION',
#                         queue_name='Pending STK Push Trigger',
#                         version_no=version_no,
#                         last_action=action_code,
#                         last_action_performed_by=request_by_username,
#                         last_action_by_provider=provider,
#                         last_action_performed_by_uuid=request_by_uuid,
#                         last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
#                     )
                
#                 SingleCIFRTRoutingLog.objects.create(internal_reference=internal_reference,
#                                                     version_no=version_no,
#                                                     tenant=tenant,
#                                                     route_dump=json.dumps(routing_entry),
#                                                     condition_dump=json.dumps(condition),
#                                                     performed_by=request_by_username,
#                                                     performed_by_provider=provider,
#                                                     performed_by_uuid=request_by_uuid,
#                                                     perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)))
                
                    
#                 SingleCIFRTApplicationLog.objects.create(internal_reference=internal_reference,
#                                                         version_no=version_no,
#                                                         tenant=tenant,
#                                                         event_name=action_code,
#                                                         action_performed_by=request_by_username,
#                                                         action_perform_provider=provider,
#                                                         action_performed_by_uuid=request_by_uuid,
#                                                         action_perform_timestamp=datetime.now(
#                                                         pytz.timezone(TIME_STAMP)))
                
#                 raise StandardException(code='ER-1114', detail="STK Push failed, Please try again later",
#                                         status_code=status.HTTP_400_BAD_REQUEST)
            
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
#                     "message": f"Account Activated successfully and STK push initiated successfully",
#                 }}

        
#         else:
            
#             SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#             present_at_branch_code=to_branch_code,
#             role_code=to_role_code,
#             queue_code='QEXCEPTION',
#             queue_name='Pending Account Activation',
#             version_no=version_no,
#             last_action=action_code,
#             last_action_performed_by=request_by_username,
#             last_action_by_provider=provider,
#             last_action_performed_by_uuid=request_by_uuid,
#             last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
#         )
#             SingleCIFRTRoutingLog.objects.create(internal_reference=internal_reference,
#                                             version_no=version_no,
#                                             tenant=tenant,
#                                             route_dump=json.dumps(routing_entry),
#                                             condition_dump=json.dumps(condition),
#                                             performed_by=request_by_username,
#                                             performed_by_provider=provider,
#                                             performed_by_uuid=request_by_uuid,
#                                             perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)))
        
#             SingleCIFRTApplicationLog.objects.create(internal_reference=internal_reference,
#                                                 version_no=version_no,
#                                                 tenant=tenant,
#                                                 event_name=action_code,
#                                                 action_performed_by=request_by_username,
#                                                 action_perform_provider=provider,
#                                                 action_performed_by_uuid=request_by_uuid,
#                                                 action_perform_timestamp=datetime.now(
#                                                     pytz.timezone(TIME_STAMP)))
#             raise StandardException(code='ER-1114', detail="Account Activation failed and STK Push initialized successfully, Please try again later",
#                                 status_code=status.HTTP_400_BAD_REQUEST)
        

            
#     except StandardException as e:
#         logger.exception(f"StandardException occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
#         raise

#     except Exception as e:
#         logger.exception(f"Exception occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
