# import json
# import logging
# from rest_framework import status
# from lib.exception_handling import StandardException
# from ....external_api.sms_utility_COB_api import send_sms
# from ..wrappers.customer_sms_template import get_customer_sms_template
# from ...client_api_wrappers.wrappers.mask_account_number import mask_account_number
# from ...config.core_config import SUCCESS, FAILED
# from ...config.journey_config import ENABLE_ACC_NUM_MASKING_SMS
# from retail_onboarding.models import SingleCIFRT

# logger = logging.getLogger(__name__)


# def send_sms_for_customers(tenant, sms_payload, internal_reference, external_reference, version_no):
#     if ENABLE_ACC_NUM_MASKING_SMS:
#         account_number = mask_account_number(sms_payload['account_number'])
#     else:
#         account_number = sms_payload['account_number']

#     sms_payload['account_number'] = account_number

#     try:
#         message_str = get_customer_sms_template(sms_payload)
#         sms_payload['message'] = message_str
#         sms_payload['mobile_number']=sms_payload['mobile_number']
#         sms_status = send_sms(data=sms_payload,
#                               internal_reference=internal_reference,
#                               external_reference=external_reference,
#                               tenant=tenant)
#         logger.warning(f"SMS Status : {sms_status}")
#         application_instance = SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                                           version_no=version_no).values().latest('version_no')
#         additional_data = json.loads(application_instance['additional_data'])
#         if sms_status["status"] == SUCCESS:
#             additional_data['sms_status'] = {"status": SUCCESS, "res": sms_status}
#             SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                        version_no=version_no).update(additional_data=json.dumps(additional_data))
#             return {"status": SUCCESS}
#         else:
#             additional_data['sms_status'] = {"status": FAILED, "res": sms_status}
#             SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                        version_no=version_no).update(additional_data=json.dumps(additional_data))
#             return {"status": FAILED}
#     except Exception as e:
#         logger.debug(f"SMS Error: {e}")
#         return {"status": FAILED}
