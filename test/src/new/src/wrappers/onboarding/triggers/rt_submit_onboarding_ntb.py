# import json
# import logging
# from datetime import datetime
# import pytz
# from django.conf import settings
# from rest_framework import status
# from retail_onboarding.models import SingleCIFRT
# from retail_onboarding.models import RetailProductMapping
# from lib.exception_handling import StandardException
# from ..wrappers.create_agreement_wrapper import create_agreement_wrapper
# from ..wrappers.sms_api_wrapper import sms_api_wrapper
# from ..wrappers.retrieve_agreement_wrapper import retrieve_agreement_wrapper
# from ..wrappers.finalize_agreement_wrapper import finalize_agreement_wrapper
# from ..wrappers.stk_push_wrapper import stk_push_api_wrapper
# from ..wrappers.update_account_status_activate import update_account_status_activate
# from ..wrappers.create_customer_request_wrapper import create_customer_request_wrapper
# from ..wrappers.create_account_wrapper import create_account
# from ....external_api.config.core_config import TIME_STAMP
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
# formatted_account_category_mapping={
#     "SAVINGS":"Savings",
#     "CURRENT":"Current"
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




# def retail_submit_onboarding(internal_reference, product_key, version_no, tenant, request_by_uuid, request_by_username,
#                              provider):
#     logger.info(f"retail_submit_onboarding input internal_reference : {internal_reference}")
#     logger.info(f"retail_submit_onboarding input product_key : {product_key}")
#     logger.info(f"retail_submit_onboarding input tenant : {tenant}")
#     try:
        
#         # mail="pavan.sathwik@affinsys.com"
        
        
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
#         branch_name = customer_data["personal_information"]["branch_selection"]["value"]["label"]
#         manager_name=customer_data["personal_information"]["manager_name"]["value"]["label"]
#         manager_email=customer_data["personal_information"]["manager_email"]["value"]["label"]
#         logger.info(f"branch_name : {branch_name}")
#         logger.info(f"manager_name : {manager_name}")
#         logger.info(f"manager_email : {manager_email}")
#         # kwargs = {
#         #     "ref": internal_reference,
#         #     "customer_name": "Test Customer",
#         #     "account_number":"123456",
#         #     "branch_name": branch_name,
#         #     "manager_name": manager_name,
#         #     "manager_email": manager_email
#         # }
#         # email_status = send_email_template_account_successful(email_address=mail,
#         #                                                           **kwargs)
#         # logger.info(f"Email Status : {email_status}")
#         additional_data = json.loads(application_instance_dict['additional_data'])
#         if customer_data["personal_information"]["prod_currency"]["value"] == "":
#             currencyDesc = customer_data["personal_information"]["prod_currency_diaspora"]["value"]["label"]
#         else:
#             currencyDesc = customer_data["personal_information"]["prod_currency"]["value"]
#         logger.info(f"currency ----{currencyDesc}")
#         currencyId = currency_mappings.get(currencyDesc, "Currency not found")
#         nationality = customer_data["personal_information"]["nationality"]["value"]["value"]
#         kin_relationship = customer_data["personal_information"]["kin_relationship"]["value"]["value"]
#         phone = customer_data["otp_verification"]["phone_number"]["value"]
#         phone_number=phone.removeprefix("+")
#         postal_address_postal_code = customer_data["address_information"]["postal_address_postal_code"]["value"]
#         email_id = customer_data["otp_verification"]["email_id"]["value"]
#         debit_card = customer_data["account_preferences"]["debit_card"]["value"]["value"]
#         salutation = customer_data["personal_information"]["salutation"]["value"]["value"]
#         passport_id_number = customer_data["personal_information"]["passport_id_number"]["value"]
#         nid_number = customer_data["personal_information"]["nid_number"]["value"]
#         branch_selection = customer_data["personal_information"]["branch_selection"]["value"]["value"]
#         first_name = customer_data["personal_information"]["first_name"]["value"]
#         middle_name = customer_data["personal_information"]["middle_name"]["value"]
#         last_name = customer_data["personal_information"]["last_name"]["value"]
#         family_status = customer_data["personal_information"]["family_status"]["value"]["value"]
#         gender = customer_data["personal_information"]["gender"]["value"]["value"]
#         postal_address_town = customer_data["address_information"]["postal_address_town"]["value"]
#         sms_alerts = customer_data["account_preferences"]["sms_alerts"]["value"]["value"]
#         statement_preferences = customer_data["account_preferences"]["statement_preferences"]["value"]["value"]
#         kra_pin = customer_data["personal_information"]["kra_pin"]["value"]
#         education_level = customer_data["personal_information"]["education_level"]["value"]["value"]
#         kin_name = customer_data["personal_information"]["kin_name"]["value"]
#         date_of_birth = customer_data["personal_information"]["date_of_birth"]["value"]
#         number_of_cheque_leaves = customer_data["account_preferences"]["number_of_cheque_leaves"]["value"][
#             "value"]
#         online_banking = customer_data["account_preferences"]["online_banking"]["value"]["value"]
#         mobile_banking_services = customer_data["account_preferences"]["mobile_banking_services"]["value"][
#             "value"]
#         chequebook = customer_data["account_preferences"]["cheque_book"]["value"]["value"]
#         passport_date_of_issue = customer_data["personal_information"]["passport_date_of_issue"]["value"]
#         addressline1 = customer_data["address_information"]["postal_address_line1"]["value"]
        
       
        
#         # Create Customer Api Call
#         logger.info(f"Constructing payload for Create Customer Request")
#         create_customer_payload = {
#             "nationality": nationality,
#             "kin_relationship": kin_relationship,
#             "phone_number": phone_number,
#             "postal_address_postal_code": postal_address_postal_code,
#             "email_id": email_id,
#             "debit_card": debit_card,
#             "salutation": salutation,
#             "passport_id_number": passport_id_number,
#             "nid_number": nid_number,
#             "branch_selection": branch_selection,
#             "first_name": first_name,
#             "middle_name": middle_name,
#             "last_name": last_name,
#             "family_status": family_status,
#             "gender": gender,
#             "postal_address_town": postal_address_town,
#             "sms_alerts": sms_alerts,
#             "statement_preferences": statement_preferences,
#             "kra_pin": kra_pin,
#             "education_level": education_level,
#             "kin_name": kin_name,
#             "date_of_birth": date_of_birth,
#             "number_of_cheque_leaves": number_of_cheque_leaves,
#             "online_banking": online_banking,
#             "mobile_banking_services": mobile_banking_services,
#             "chequebook": chequebook,
#             "passport_date_of_issue": passport_date_of_issue,
#             "addressline1" : addressline1,
#             "currency" : currencyId
#         }
       
#         # Check if create_customer_result exists and has a successful status
#         if "create_customer_result" in additional_data and additional_data["create_customer_result"].get("status") == SUCCESS:
#             logger.info("create customer result was found")
#             create_customer_response = additional_data["create_customer_result"]
#             logger.info(f"Using existing successful create_customer_result: {create_customer_response}")
#         else:
#             logger.info("existing data is not found so calling the api again")
#             # Call Create Customer API
#             create_customer_result = create_customer_request_wrapper(
#                 data=create_customer_payload,
#                 tenant=tenant,
#                 internal_reference=internal_reference,
#                 external_reference=external_reference
#             )
#             logger.info(f"Create Customer Result: {create_customer_result}")

#             # Process Create Customer API response
#             if create_customer_result["status"] == SUCCESS:
#                 create_customer_response = {
#                     "status": SUCCESS,
#                     "customerId": create_customer_result.get("customerId", ""),
#                     "currencyId": create_customer_result.get("currencyId", ""),
#                     "cdigit": create_customer_result.get("cdigit", "")
#                 }
#                 additional_data["create_customer_result"] = create_customer_response

#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                 submit_by_uuid=request_by_uuid,
#                 submit_by=request_by_username,
#                 submit_by_provider=provider,
#                 submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                 additional_data=json.dumps(additional_data),
#                 cif=create_customer_response.get("customerId","")
#             )
#             elif create_customer_result["status"] == "Existing user":
#                 logger.info("User details already exist.")
#                 create_customer_response = {
#                     "status": FAILED,
#                     "customerId": create_customer_result.get("customerId", ""),
#                     "currencyId": create_customer_result.get("currencyId", ""),
#                     "cdigit": create_customer_result.get("cdigit", "")
#                 }
#                 additional_data["create_customer_result"] = create_customer_response
#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     additional_data=json.dumps(additional_data)
#                 )
#                 raise StandardException(
#                     code='ER-1114', detail="Cannot create a account currently, Please try again later",
#                     status_code=status.HTTP_400_BAD_REQUEST
#                 )
#             else:
#                 logger.error("Create Customer API Failure")
#                 create_customer_response = {
#                     "status": FAILED,
#                     "customerId": create_customer_result.get("customerId", ""),
#                     "currencyId": create_customer_result.get("currencyId", ""),
#                     "cdigit": create_customer_result.get("cdigit", "")
#                 }
#                 additional_data["create_customer_result"] = create_customer_response
#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     additional_data=json.dumps(additional_data)
#                 )
#                 raise StandardException(
#                     code='ER-1114', detail="Cannot create a account currently, Please try again later",
#                     status_code=status.HTTP_400_BAD_REQUEST
#                 )
        
#         file_status = application_instance_dict['file_upload_status']

#         logger.info(f"the file upload status is -----{file_status}")
#         if file_status == 'Y':
#             logger.info(f"the files for the applications were already uploaded")
#         else:
#             upload = file_upload_test(
#                 tenant=tenant,
#                 internal_reference=internal_reference,
#                 version_no=version_no,
#                 custID=create_customer_response.get("customerId", "")
#             )
#             if upload["status"] == "SUCCESS":
#                 logger.info("File upload successful.")
#             else:
#                 logger.error(f"File upload failure: {upload['message']}")

      

#         # Final response logging
#         # logger.info(f"Final create customer response: {create_customer_response}")
#         if retail_account_category == "CURRENT" and str(product_id) not in ["31521","31705","31600","31531"]:
#             # Create Agreement Api Call
#             if "finalize_agreement_result" in additional_data and additional_data["finalize_agreement_result"].get("status") == SUCCESS:
#                 logger.info("agreement results are found so skipping the agreement creation")
#             else:
        
#                 logger.info(f"Constructing payload for Create Agreement Request")
#                 create_agreement_payload = {
#                     "currency": currency_mappings.get(currencyDesc, "Currency not found"),
#                     "customerCDigit": additional_data.get("create_customer_result",{}).get("cdigit", ""),
#                     "customerId": additional_data.get("create_customer_result",{}).get("customerId", "")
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
#                 retrieve_agreement_payload = {
#                     "customerCDigit": additional_data.get("create_customer_result",{}).get("cdigit", ""),
#                     "customerId": additional_data.get("create_customer_result",{}).get("customerId", ""),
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


#                 finalize_agreement_payload = {
#                     "customerCDigit": additional_data.get("create_customer_result",{}).get("cdigit", ""),
#                     "customerId": additional_data.get("create_customer_result",{}).get("customerId", ""),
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
#         else:
#             logger.info("selected account is not current  or special product type under current so, skipping the agreement calls")
            
#         if "account_creation_result" in additional_data and additional_data["account_creation_result"].get("status") == SUCCESS:
#             logger.info("account creation result was found")
#         else:

#             logger.info(f"Calling CBS API for Account Creation")
#             logger.info(f"customer_data : {customer_data}")
#             logger.info(f"additional_data : {additional_data}")
#             logger.info(f"application_instance_dict : {application_instance_dict}")

#             currencyDesc = customer_data["personal_information"]["prod_currency"]["value"]
#             productId = product_id
#             currencyId = currency_mappings.get(currencyDesc, "")
#             full_name = f"{first_name} {middle_name} {last_name}"
#             if str(product_id) in ["31521","31705","31600","31531"]:
#                 profitsAccountCd="0"
#             else:
#                 profitsAccountCd="0" if retail_account_category == "SAVINGS" else additional_data.get("finalize_agreement_result",{}).get("profitsAccountCd", "")

#             if str(product_id) in ["31521","31705","31600","31531"]:
#                 profitsAccountNumber=""
#             else:
#                 profitsAccountNumber="" if retail_account_category == "SAVINGS" else additional_data.get("finalize_agreement_result",{}).get("profitsAccountNumber", "")

#             inAccTypeGenericDetailSerialNum="1" if retail_account_category == "SAVINGS" else "33000"
#             inAddExcesLimitLnsInterestIdInterest="0" if retail_account_category == "SAVINGS" else "31700"
#             inCrnLnsInterestIdInterest= inCrnLnsInterestIdInterest_mapping.get(productId, "")
#             inDbLnsInterestIdInterest= inDbLnsInterestIdInterest_mapping.get(productId, "")
#             inCustCategGenericDetailSerialNum="30022"
#             inDepositAccountDepositType="1" if retail_account_category == "SAVINGS" else "5"
#             inDepositAccountStatementIssFreq=statement_preferences
#             create_account_payload={
#                 "customerCDigit":additional_data.get("create_customer_result",{}).get("cdigit", ""),
#                 "customerId":additional_data.get("create_customer_result",{}).get("customerId", ""),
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
#                 "ref": internal_reference,
#                 "customer_name": full_name,
#                 "account_number":account_num1,
#                 "branch_name": branch_name,
#                 "manager_name": manager_name,
#                 "manager_email": manager_email,
#                 "account_category":formatted_account_category_mapping.get(retail_account_category),
#                 "amount":amount

#             }
#                 sms_template_payload={
#                 "account_number":account_num1
#             }
#                 success_sms_message=account_opening_success_sms_template(sms_template_payload)
#                 sms_payload={
#                 "mobile_number":phone_number,
#                 "message":success_sms_message
#             }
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
#                     logger.info(f"SMS sending failed")
                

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

                
#         if "stk_push_response" in additional_data and additional_data["stk_push_response"].get("status") == SUCCESS:
#             logger.info("stk push response was found")
#         else:

#             STK_PUSH_PAYLOAD={
#                 "amount": amount,
#                 "phoneNumber": phone_number,
#                 "accountReference": additional_data['account_creation_result']['details']['profitsAccountNumber'],
#                 "transactionDesc":f"DAO{additional_data['account_creation_result']['details']['profitsAccountNumber']}",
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
#                     "message": f"Congratulations! Account Created Successfully in blocked state,Account number is {account_num1} and stk push failed",
#                 }}
            
#         if "update_account_status_result" in additional_data and additional_data["update_account_status_result"].get("status") == SUCCESS:
#             logger.info("update account status result was found")
#         else:
#             update_account_status_payload = {
#                 "customerIdCD":additional_data['account_creation_result']['details']['customerCDigit'],
#                 "customer_id":additional_data['account_creation_result']['details']['customerId'],
#                 "profitsAccountNumber":additional_data['account_creation_result']['details']['profitsAccountNumber'],
#                 "profitsAccountCd":"0"
#             }
#             update_account_status_result=update_account_status_activate(data=update_account_status_payload,
#                                                                         tenant=tenant,
#                                                                         internal_reference=internal_reference,
#                                                                         external_reference=external_reference)
#             if update_account_status_result["status"] == "Success":
#                 logger.info(f"update account status api Success")
#                 additional_data["update_account_status_result"] = update_account_status_result
#                 SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
#                     submit_by_uuid=request_by_uuid,
#                     submit_by=request_by_username,
#                     submit_by_provider=provider,
#                     submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     additional_data=json.dumps(additional_data)
#                 )
#                 return {"stage": "FULL","status": "success", "result": {
#                     "message": f"Congratulations! Account Created Successfully,Activated account number is {account_num1}",
#                 }}
            
#             else:
#                 SingleCIFRT.objects.filter(internal_reference=internal_reference, version_no=version_no).update(
#                         submit_by_uuid=request_by_uuid,
#                         submit_by=request_by_username,
#                         submit_by_provider=provider,
#                         submit_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
#                     )
#                 return {"stage": "PARTIAL","status": "success", "result": {
#                     "message": f"Congratulations! Account Created Successfully,Account number is {account_num1} in blocked status and STK push initialized successfully",
#                 }}
            
#     except StandardException as e:
#         logger.exception(f"StandardException occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
#         raise

#     except Exception as e:
#         logger.exception(f"Exception occurred (retail_submit_onboarding) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
