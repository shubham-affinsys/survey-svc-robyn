# import json
# import logging
# import os
# import requests
# from rest_framework import status
# from lib.exception_handling import StandardException
# from ....client_api_extension.misc.search_by_contact_api import search_by_contact
# from ....config.application_config import IN_PROGRESS_QUEUE_CODE, KYC_HOST, KYC_PORT, APPLICATION_COMPLETE_QUEUE_CODE
# from ....config.core_config import SUCCESS
# from retail_onboarding.models import RetailProductMapping, SingleCIFRT
#
# logger = logging.getLogger(__name__)
#
# NTB_PROVIDER_URL = os.environ.get("NTB_PROVIDER_URL")
# NTB_PROVIDER_API_TIMEOUT = int(os.environ.get("NTB_PROVIDER_API_TIMEOUT"))
#
# KYC_URL = f'http://{KYC_HOST}:{KYC_PORT}/ekyc/master/search-by-email/'
#
#
# def get_user_preferences(request_by_username: str, request_by_uuid: str, tenant: str, session_id: str):
#     logger.info(
#         f"Request Recieved : request_by_username : {request_by_username}, tenant : {tenant}, request_by_uuid : {request_by_uuid}")
#     body = {
#         "email": request_by_username
#     }
#     logger.info(f"Calling NTB Provider with payload : {body}")
#     headers = {'Cookie': f'tenant={tenant}'}
#     provider_response = requests.post(NTB_PROVIDER_URL, data=body, headers=headers, timeout=NTB_PROVIDER_API_TIMEOUT)
#     res = json.loads(provider_response.text)
#     logger.info(f"Response from NTB Provider : {res}")
#
#     # Dedup check payload
#     dedup_payload = {
#         "email": request_by_username,
#         "mobile_number": res['mobile_number']
#     }
#
#     search_by_contact_response = search_by_contact(data=dedup_payload, tenant=tenant)
#     logger.info(f"Response from Search By Contact : {search_by_contact_response}")
#     if search_by_contact_response['status'] == SUCCESS:
#         is_cust = search_by_contact_response['is_cust']
#     else:
#         raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
#
#     if provider_response.status_code == 200:
#         obj = RetailProductMapping.objects.filter(product_key="BB001").values().first()
#         mobile_number = res['mobile_number']
#         user_preferences = {
#             "tenant": tenant,
#             "product_key": "BB001",
#             "product_name": "BB KYC",
#             "product_category": "kyc",
#             "product_channel": "Self",
#             "product_details": obj
#         }
#         output = {
#             "previous_application": "",
#             "mobile_number": mobile_number,
#             "user_preferences": user_preferences,
#             "is_cust": False,
#             "allow_secondary_product": False
#         }
#         kyc_body = json.dumps({
#             "email_address": request_by_username
#         })
#         kyc_header = {'Cookie': f'tenant={tenant}',
#                       'Content-Type': 'application/json'
#                       }
#         kyc_response = requests.post(KYC_URL, data=kyc_body, headers=kyc_header, timeout=NTB_PROVIDER_API_TIMEOUT)
#         logger.info(f"Response from KYC : {kyc_response.text}")
#         if kyc_response.status_code == 200:
#             kyc_response_json = json.loads(kyc_response.text)
#             if kyc_response_json['is_cust'] and kyc_response_json['status'] == 'record_found':
#                 retail_application = SingleCIFRT.objects.filter(tenant=tenant, kyc_reference=kyc_response_json[
#                     'internal_reference']).values().first()
#
#                 if retail_application and kyc_response_json['queue_code'] == APPLICATION_COMPLETE_QUEUE_CODE:
#                     logger.info(f"Found Application : {retail_application}")
#                     logger.info(f"Previous Application found : {retail_application}")
#                     product_key = retail_application['product_id']
#                     product_obj = RetailProductMapping.objects.filter(tenant=tenant,
#                                                                       product_key=product_key).values().latest('id')
#                     output = {
#                         "previous_application": retail_application['internal_reference'],
#                         "kyc_reference": kyc_response_json['internal_reference'],
#                         "mobile_number": mobile_number,
#                         "user_preferences": {
#                             "tenant": tenant,
#                             "product_key": product_key,
#                             "product_name": product_obj['product_name'],
#                             "product_category": "rt",
#                             "product_channel": "Self",
#                             "product_details": obj
#                         },
#                         "product_category": "rt",
#                         "allow_secondary_product": False,
#                         "is_cust": is_cust
#                     }
#                     if retail_application['queue_code'] == APPLICATION_COMPLETE_QUEUE_CODE:
#                         output = {
#                             "previous_application": "",
#                             "kyc_reference": kyc_response_json['internal_reference'],
#                             "mobile_number": mobile_number,
#                             "user_preferences": {},
#                             "product_category": "rt",
#                             "is_cust": True,
#                             "message": "Our records indicate that you are an existing customer, you can open your secondary account via Personal Online Banking. Thank you for choosing Kina Bank",
#                             "allow_secondary_product": False
#                         }
#                         return {
#                             "status": SUCCESS,
#                             "result": output
#                         }
#                     else:
#                         return {
#                             "status": SUCCESS,
#                             "result": output
#                         }
#                 else:
#                     output = {
#                         "previous_application": "",
#                         "kyc_reference": kyc_response_json['internal_reference'],
#                         "mobile_number": mobile_number,
#                         "user_preferences": {},
#                         "product_category": "rt",
#                         "is_cust": is_cust,
#                         "allow_secondary_product": False
#                     }
#                     if is_cust:
#                         output['message'] = "Our records indicate that you are an existing customer, you can open your secondary account via Personal Online Banking. Thank you for choosing Kina Bank”"
#
#                     return {
#                         "status": SUCCESS,
#                         "result": output
#                     }
#
#             elif not kyc_response_json['is_cust'] and kyc_response_json['status'] == 'not_found':
#                 output = {
#                     "previous_application": "",
#                     "mobile_number": mobile_number,
#                     "user_preferences": {
#                         "tenant": tenant,
#                         "product_key": "BB001",
#                         "product_name": "BB KYC",
#                         "product_category": "kyc",
#                         "product_channel": "Self",
#                         "product_details": obj
#                     },
#                     "product_category": "kyc",
#                     "is_cust": is_cust,
#                     "allow_secondary_product": False
#                 }
#                 if is_cust:
#                     output['message'] = "Our records indicate that you are an existing customer, you can open your secondary account via Personal Online Banking. Thank you for choosing Kina Bank”"
#
#                 return {
#                     "status": SUCCESS,
#                     "result": output
#                 }
#             elif not kyc_response_json['is_cust'] and kyc_response_json['queue_code'] == IN_PROGRESS_QUEUE_CODE:
#                 output = {
#                     "previous_application": kyc_response_json['internal_reference'],
#                     "mobile_number": mobile_number,
#                     "user_preferences": {
#                         "tenant": tenant,
#                         "product_key": "BB001",
#                         "product_name": "BB KYC",
#                         "product_category": "kyc",
#                         "product_channel": "Self",
#                         "product_details": obj
#                     },
#                     "product_category": "kyc",
#                     "is_cust": is_cust,
#                     "allow_secondary_product": False
#                 }
#                 if is_cust:
#                     output[
#                         'message'] = "Our records indicate that you are an existing customer, you can open your secondary account via Personal Online Banking. Thank you for choosing Kina Bank”"
#
#                 return {
#                     "status": SUCCESS,
#                     "result": output
#                 }
#             else:
#                 output = {
#                     "mobile_number": mobile_number,
#                     "application_status": "pending_approval",
#                     "user_preferences": {},
#                     "is_cust": is_cust,
#                     "message": "Your application is under process. Please contact the bank",
#                     "allow_secondary_product": False
#                 }
#
#                 return {
#                     "status": SUCCESS,
#                     "result": output
#                 }
#         else:
#             return {
#                 "status": SUCCESS,
#                 "result": output
#             }
#     else:
#         logger.exception("Exception (Exception)")
#         raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
