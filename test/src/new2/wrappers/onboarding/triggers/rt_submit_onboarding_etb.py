# import json
# import logging
# from datetime import datetime
# import pytz
# from rest_framework import status
# from retail_onboarding.models import SingleCIFRT,RetailProductMapping
# from lib.exception_handling import StandardException
# from ..wrappers.dedup_api_wrapper import dedup_wrapper
# from ..wrappers.secondary_account_creation_wrapper import secondary_account_payload_wrapper
# from ...config.core_config import  TIME_STAMP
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
# formatted_account_category_mapping={
#     "SAVINGS":"Savings",
#     "CURRENT":"Current"
# }

# Term_deposit_product_mappings = {
#     "RT045": "31202",
#     "RT046": "31232",
#     "RT047": "31231",
#     "RT048": "31230",
#     "RT049": "31204",
#     "RT050": "31203",
#     "RT051": "31201",
#     "RT052": "31220",
#     "RT053": "31222",
#     "RT054": "31221",
#     "RT055": "31202",
#     "RT056": "31232",
#     "RT057": "31231",
#     "RT058": "31230",
#     "RT059": "31204",
#     "RT060": "31203",
#     "RT061": "31201",
#     "RT062": "31220",
#     "RT063": "31222",
#     "RT064": "31221"
# }

# inDbLnsInterestIdInterest_mapping = {
#     "31715": "36000",
#     "31310": "36000",
#     "31130": "36000",
#     "31131": "36000",
#     "31132": "36000",
#     "31105": "36000",
#     "31400": "36000",
#     "31200": "36000",
#     "31730": "30089",
#     "31731": "30089",
#     "31732": "30089",
#     "31808": "30089",
#     "31810": "30080",
#     "31703": "30089",
#     "31718": "30089",
#     "31521": "31700",
#     "31705": "31700",
#     "31600": "31700",
#     "31531": "31700",
#     "31202": "37000",
#     "31232": "37000",
#     "31231": "37000",
#     "31230": "37000",
#     "31204": "37000",
#     "31203": "37000",
#     "31201": "37000",
#     "31220": "37000",
#     "31222": "37000",
#     "31221": "37000",
#     "31710": "30089",
#     "31720": "30080",
#     "31300": "36000"
# }
# inCrnLnsInterestIdInterest_mapping = {
#     "31715": "31715",
#     "31310": "31108",
#     "31130": "31130",
#     "31131": "31130",
#     "31132": "31130",
#     "31105": "31105",
#     "31400": "31400",
#     "31200": "31200",
#     "31730": "31716",
#     "31731": "31716",
#     "31732": "31716",
#     "31808": "900",
#     "31810": "900",
#     "31703": "900",
#     "31718": "900",
#     "31521": "900",
#     "31705": "900",
#     "31600": "900",
#     "31531": "900",
#     "31202": "31202",
#     "31232": "31204",
#     "31231": "31204",
#     "31230": "31204",
#     "31204": "31204",
#     "31203": "31203",
#     "31201": "31201",
#     "31220": "31201",
#     "31222": "31201",
#     "31221": "31201",
#     "31710": "900",
#     "31720": "900",
#     "31300": "31300"
# }

# inDepositAccountDepositType_mapping={
#     "Savings":"1",
#     "Current":"5",
#     "Term Deposit":"2"
# }






# def secondary_rt_submit_onboarding(internal_reference,
#                                    product_key,
#                                    version_no,
#                                    tenant,
#                                    request_by_uuid,
#                                    request_by_username,
#                                    provider):
#     logger.info(f"secondary_rt_submit_onboarding input internal_reference : {internal_reference}")
#     logger.info(f"secondary_rt_submit_onboarding input product_key : {product_key}")
#     logger.info(f"secondary_rt_submit_onboarding input tenant : {tenant}")
#     try:
        
#         # application_instance_dict = SingleCIFRT.objects.filter(internal_reference=internal_reference,
#         #                                                        version_no=version_no).values().latest('version_no')
#         application_instance_dict = SingleCIFRT.objects.filter(internal_reference=internal_reference, tenant=tenant).values().first()
#         customer_data = json.loads(application_instance_dict['data'])
#         if customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"] == "":
#             product=customer_data["secondary_personal_information"]["product_type_agent"]["value"]["value"]
#         else:
#             product=customer_data["secondary_personal_information"]["product_type_staff"]["value"]["value"]

#         logger.info(f"product is ------{product}")
#         account_type = customer_data["secondary_personal_information"]["account_type"]["value"]["label"]
#         if account_type == "Term Deposit":
#             product_id = Term_deposit_product_mappings.get(product)
#         else:
#             product_id = RetailProductMapping.objects.filter(product_key=product).values_list("scheme_code", flat=True).first()
#         retail_account_category=RetailProductMapping.objects.filter(product_key=product).values_list("retail_account_category", flat=True).first()
#         logger.info(f"retail_account_category : {retail_account_category}")
#         amount=charges_mappings.get(retail_account_category)
#         logger.info(f"amount : {amount}")
#         logger.info(f"the product id is -------------{product_id}")
#         external_reference = application_instance_dict['external_reference']
#         version_no = application_instance_dict['version_no']
#         branch_name = customer_data["secondary_personal_information"]["branch_selection"]["value"]["label"]
#         manager_name=customer_data["secondary_personal_information"]["manager_name"]["value"]["label"]
#         manager_email=customer_data["secondary_personal_information"]["manager_email"]["value"]["label"]
#         logger.info(f"branch_name : {branch_name}")
#         logger.info(f"manager_name : {manager_name}")
#         logger.info(f"manager_email : {manager_email}")
#         additional_data = json.loads(application_instance_dict['additional_data'])
#         if customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["value"] =="":
#             currencyDesc = customer_data["secondary_personal_information"]["prod_currency_agent"]["value"]["label"]
#         else:
#             currencyDesc = customer_data["secondary_personal_information"]["prod_currency_staff"]["value"]["label"]
#         logger.info(f"currencyDescription is ----{currencyDesc}")
#         phone = customer_data["otp_verification"]["phone_number"]["value"]
#         phone_number=phone.removeprefix("+")
#         email_id = customer_data["otp_verification"]["email_id"]["value"]
#         statement_preferences = customer_data["secondary_account_preferences"]["statement_preferences"]["value"]["value"]
#         first_name = customer_data["secondary_personal_information"]["first_name"]["value"]
#         middle_name = customer_data["secondary_personal_information"]["middle_name"]["value"]
#         last_name = customer_data["secondary_personal_information"]["last_name"]["value"]
#         logger.info(f"additional date -----{additional_data}")
#         # logger.info(f"dedup result ----{additional_data["dedup_check_result"]}")
#         cdigit = additional_data["dedup_check_result"]["result"]["dedup_details"][0]["customerCDigit"]
#         customerId = additional_data["dedup_check_result"]["result"]["dedup_details"][0]["customerCustId"]
#         currencyId = currency_mappings.get(currencyDesc, "")
#         SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     cif = customerId
#                 )
#         if account_type == "Current" and str(product_id) not in ["31521","31705","31600","31531"]:

#             # Create Agreement Api Call
#             if "finalize_agreement_result" in additional_data and additional_data["finalize_agreement_result"].get("status") == SUCCESS:
#                 logger.info("All agreement results are found so skipping the agreement creation")

#             else:
            
#                 logger.info(f"Constructing payload for Create Agreement Request")
#                 create_agreement_payload = {
#                     "currency": currency_mappings.get(currencyDesc, "Currency not found"),
#                     "customerCDigit": cdigit,
#                     "customerId": customerId
#                 }
#                 logger.info(f"Constructed Payload is ---------- {create_agreement_payload}")

#                 create_agreement_result = create_agreement_wrapper(data=create_agreement_payload,
#                                                                 tenant=tenant,
#                                                                 internal_reference=internal_reference,
#                                                                 external_reference=external_reference,
#                                                                 )
#                 logger.info(f"Create Agreement Result is ---------{create_agreement_result}")

#                 if create_agreement_result["status"] == SUCCESS:
#                     logger.info(f"create agreement api Success")
#                     create_agreement_response = {
#                         "status": SUCCESS,
#                         "agreementSN": create_agreement_result.get("agreementSN", ""),
#                         "customerId": create_agreement_result.get("customerId", ""),
#                         "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
#                         "profitsAccountCd": create_agreement_result.get("profitsAccountCd", ""),
#                         "profitsAccountAgrSn": create_agreement_result.get("profitsAccountAgrSn", ""),
#                         "profitsAccountPrftSystem": create_agreement_result.get("profitsAccountPrftSystem", ""),
#                         "profitsAccountProductId": create_agreement_result.get("profitsAccountProductId", "")
#                     }
#                     logger.info(f"Create agreement Result constructed for additional data ---------{create_agreement_response}")
#                     additional_data["create_agreement_result"] = create_agreement_response
#                     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                         additional_data=json.dumps(additional_data)
#                     )
#                 else:
#                     raise StandardException(code='ER-1115', detail="Cannot create a account currently, Please try again later",
#                                             status_code=status.HTTP_400_BAD_REQUEST)
                    
                    
#                 # Retrieve Agreement Api Call
#                 logger.info(f"Constructing payload for Retrieve Agreement Request")

#                 retrieve_agreement_payload = {
#                     "customerCDigit": cdigit,
#                     "customerId": customerId,
#                     "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
#                     "profitsAccountCd": create_agreement_result.get("profitsAccountCd", "")
#                 }
#                 logger.info(f"Constructed Payload is ---------- {retrieve_agreement_payload}")

#                 retrieve_agreement_result = retrieve_agreement_wrapper(data=retrieve_agreement_payload,
#                                                                     tenant=tenant,
#                                                                     internal_reference=internal_reference,
#                                                                     external_reference=external_reference,
#                                                                     )
#                 logger.info(f"Retrieve Agreement Result is ---------{retrieve_agreement_result}")

#                 if retrieve_agreement_result["status"] == SUCCESS:
#                     logger.info(f"retrieve agreement api Success")
#                     retrieve_agreement_response = {
#                         "status": SUCCESS,
#                         "agreementSN": retrieve_agreement_result.get("agreementSN", ""),
#                         "outAgreementTmstamp": retrieve_agreement_result.get("outAgreementTmstamp", "")
#                     }
#                     logger.info(f"Retrieve agreement Result constructed for additional data ---------{retrieve_agreement_response}")
#                     additional_data["retrieve_agreement_result"] = retrieve_agreement_response
#                     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                         additional_data=json.dumps(additional_data)
#                     )
#                 else:
#                     logger.info("Retrieve Agreement API Failure")
#                     raise StandardException(code='ER-1115', detail="Cannot create a account currently, Please try again later",
#                                             status_code=status.HTTP_400_BAD_REQUEST)
                    

#                 # Finalize Agreement Api Call
#                 logger.info(f"Constructing payload for Finalize Agreement Request")

#                 finalize_agreement_payload = {
#                     "customerCDigit": cdigit,
#                     "customerId": customerId,
#                     "profitsAccountNumber": create_agreement_result.get("profitsAccountNumber", ""),
#                     "profitsAccountCd": create_agreement_result.get("profitsAccountCd", ""),
#                     "outAgreementTmstamp": retrieve_agreement_result.get("outAgreementTmstamp", ""),
#                     "currency": currency_mappings.get(currencyDesc, "")
#                 }
#                 logger.info(f"Constructed Payload is ---------- {finalize_agreement_payload}")

#                 finalize_agreement_result = finalize_agreement_wrapper(data=finalize_agreement_payload,
#                                                                     tenant=tenant,
#                                                                     internal_reference=internal_reference,
#                                                                     external_reference=external_reference,
#                                                                     )
#                 logger.info(f"Finalize Agreement Result is ---------{finalize_agreement_result}")

#                 if finalize_agreement_result["status"] == SUCCESS:
#                     logger.info(f"finalize agreement api Success")
#                     finalize_agreement_response = {
#                         "status": SUCCESS,
#                         "agreementSN": finalize_agreement_result.get("agreementSN", ""),
#                         "profitsAccountNumber": finalize_agreement_result.get("profitsAccountNumber", ""),
#                         "profitsAccountCd": finalize_agreement_result.get("profitsAccountCD", "")
#                     }
#                     logger.info(
#                         f"Finalize agreement Result constructed for additional data ---------{finalize_agreement_response}")
#                     additional_data["finalize_agreement_result"] = finalize_agreement_response
#                     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                         additional_data=json.dumps(additional_data)
#                     )
#                 else:
#                     logger.info("Finalize Agreement API Failure")
#                     raise StandardException(code='ER-1115', detail="Cannot create a account currently, Please try again later",
#                                             status_code=status.HTTP_400_BAD_REQUEST)
            
                
#         if "account_creation_result" in additional_data and additional_data["account_creation_result"].get("status") == SUCCESS:
#             logger.info("Account Creation Result was found")
#         else:

#             logger.info(f"Calling CBS API for Account Creation")
#             logger.info(f"customer_data : {customer_data}")
#             logger.info(f"additional_data : {additional_data}")
#             logger.info(f"application_instance_dict : {application_instance_dict}")

#             customerCDigit =cdigit
#             customerId = customerId
#             # currencyDesc = customer_data["secondary_personal_information"]["prod_currency"]["value"]
#             productId = product_id
#             currencyId = currency_mappings.get(currencyDesc, "")
#             full_name = f"{first_name} {middle_name} {last_name}"

#             if str(product_id) in ["31521","31705","31600","31531"]:
#                 profitsAccountCd="0"
#             else:
#                 profitsAccountCd= additional_data.get("finalize_agreement_result",{}).get("profitsAccountCd", "") if account_type == "Current" else "0"

#             if str(product_id) in ["31521","31705","31600","31531"]:
#                 profitsAccountNumber=""
#             else:
#                 profitsAccountNumber=additional_data.get("finalize_agreement_result",{}).get("profitsAccountNumber", "") if account_type == "Current" else ""

#             inAccTypeGenericDetailSerialNum="33000" if account_type == "Current" else "1"
#             inAddExcesLimitLnsInterestIdInterest="31700" if account_type == "Current" else "0"
#             inCrnLnsInterestIdInterest= inCrnLnsInterestIdInterest_mapping.get(productId, "")
#             inDbLnsInterestIdInterest= inDbLnsInterestIdInterest_mapping.get(productId, "")
#             inCustCategGenericDetailSerialNum="30022"
#             inDepositAccountDepositType=inDepositAccountDepositType_mapping.get(account_type, "")
#             inDepositAccountStatementIssFreq=statement_preferences

#             create_account_payload={
#                 "customerCDigit":cdigit,
#                 "customerId":customerId,
#                 "currencyDesc":currencyDesc,
#                 "productId":productId,
#                 "currencyId":currencyId,
#                 "customerFullname" :full_name,
#                 "profitsAccountCd": profitsAccountCd,
#                 "profitsAccountNumber": profitsAccountNumber,
#                 "inAccTypeGenericDetailSerialNum": inAccTypeGenericDetailSerialNum,
#                 "inAddExcesLimitLnsInterestIdInterest": inAddExcesLimitLnsInterestIdInterest,
#                 "inCrnLnsInterestIdInterest": inCrnLnsInterestIdInterest,
#                 "inDbLnsInterestIdInterest": inDbLnsInterestIdInterest,
#                 "inCustCategGenericDetailSerialNum": inCustCategGenericDetailSerialNum,
#                 "inDepositAccountDepositType": inDepositAccountDepositType,
#                 "inDepositAccountStatementIssFreq": inDepositAccountStatementIssFreq
#             }
#             output = create_account(data=create_account_payload,
#                                         tenant=tenant,
#                                         internal_reference=internal_reference,
#                                         external_reference=external_reference)

#             if output['status'] == "Success":
#                 logger.info("***** CBS API call is successfully completed *******")
#                 logger.info(f"output : {output}")

#                 account_num1=output["details"]["profitsAccountNumber"]
#                 logger.info(f"Account Creation Successful")
#                 additional_data["account_creation_result"] = output

#                 kwargs = {
#                     "ref": internal_reference,
#                     "customer_name": full_name,
#                     "account_number":account_num1,
#                     "branch_name": branch_name,
#                     "manager_name": manager_name,
#                     "manager_email": manager_email,
#                     "account_category":formatted_account_category_mapping.get(retail_account_category),
#                     "amount":amount
#                     }
#                 sms_template_payload={
#                     "account_number":account_num1
#                 }
#                 success_sms_message=account_opening_success_sms_template(sms_template_payload)
#                 sms_payload={
#                     "mobile_number":phone_number,
#                     "message":success_sms_message
#                 }

#                 # sending acknowledgement email to customers
#                 email_status = send_email_template_account_successful(email_address=email_id,
#                                                                     **kwargs)
#                 logger.info(f"Email Status : {email_status}")

#                 # sending sms to customers
#                 sms_status = sms_api_wrapper(data=sms_payload,
#                                             tenant=tenant,
#                                             internal_reference=internal_reference,
#                                             external_reference=external_reference)
#                 logger.info(f"SMS Status : {sms_status}")
#                 if sms_status["status"] == "Success":
#                     logger.info(f"SMS sent successfully")
#                 else:
#                     logger.info(f"SMS sent failed")



#                 SingleCIFRT.objects.filter(internal_reference=internal_reference, version_no=version_no).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     additional_data=json.dumps(additional_data),
#                     account_num1=account_num1)

#             else:
#                 logger.warning(f"Account Creation Failure")
#                 SingleCIFRT.objects.filter(internal_reference=internal_reference, version_no=version_no).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     )
#                 raise StandardException(code='ER-1114', detail="Cannot create an account currently, Please try again later",
#                                         status_code=status.HTTP_400_BAD_REQUEST)
            
#         if ("stk_push_response" in additional_data and additional_data["stk_push_response"].get("status") == "Success") or (account_type == "Term Deposit"):
#             logger.info("stk push result was found or account type is term deposit")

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
#                 SingleCIFRT.objects.filter(internal_reference=internal_reference, version_no=version_no).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     )
#                 return {"stage": "STK_PUSH_UPDATE","status": "success", "result": {
#                     "message": f"Congratulations! Account Created Successfully in blocked state ,Account number is {account_num1} and stk push failed",
#                 }}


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

#             return {"stage": "FULL","status": "success", "result": {
#                 "message": f"Congratulations! Account Created Successfully,Account number is {account_num1}",
#             }}

#         else:
#             SingleCIFRT.objects.filter(internal_reference=internal_reference, version_no=version_no).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                 )
#             return {"stage": "PARTIAL","status": "success", "result": {
#                 "message": f"Congratulations! Account Created Successfully,Account number is {account_num1} in blocked status and STK push initialized successfully",
#             }}


#     except StandardException as e:
#         logger.exception(f"StandardException occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
#         raise

#     except Exception as e:
#         logger.exception(f"Exception occurred (secondary_rt_submit_onboarding) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
