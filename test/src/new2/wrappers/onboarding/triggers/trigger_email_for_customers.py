# import json
# import logging
# from django.conf import settings
# from django.core.mail import EmailMultiAlternatives
# from rest_framework import status
# from lib.exception_handling import StandardException
# from ..wrappers.mask_account_number import mask_account_number
# from ...client_api_wrappers.wrappers.customer_email_template import get_customer_email_template
# from ...config.core_config import SUCCESS, FAILED
# from ...config.journey_config import ENABLE_ACC_NUM_MASKING_EMAIL, BANK_LOCATION
# from retail_onboarding.models import SingleCIFRT

# logger = logging.getLogger(__name__)


# def send_email_for_customers(email_payload, internal_reference, version_no):
#     if ENABLE_ACC_NUM_MASKING_EMAIL:
#         account_number = mask_account_number(email_payload['account_number'])
#     else:
#         account_number = email_payload['account_number']
#     email_payload['account_number'] = account_number

#     try:
#         msg = EmailMultiAlternatives(
#             subject=f"Welcome to First Capital Bank - {BANK_LOCATION}",
#             from_email=settings.EMAIL_HOST_USER,
#             to=[email_payload["email_address"]],
#         )
#         message_str = get_customer_email_template(email_payload=email_payload)
#         msg.attach_alternative(message_str, "text/html")
#         email_status = msg.send()
#         application_instance = SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                                           version_no=version_no).values().latest('version_no')
#         additional_data = json.loads(application_instance['additional_data'])
#         logger.warning(f"Email Status : {email_status}")
#         if email_status:
#             additional_data['email_status'] = {"status": SUCCESS, "res": email_status}
#             SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                        version_no=version_no).update(additional_data=json.dumps(additional_data))
#             return {"status": SUCCESS}
#         else:
#             additional_data['email_status'] = {"status": FAILED}
#             SingleCIFRT.objects.filter(internal_reference=internal_reference,
#                                        version_no=version_no).update(additional_data=json.dumps(additional_data))
#             return {"status": FAILED}
#     except Exception as e:
#         logger.exception(f"Email Error: {e}")
#         return {"status": FAILED}
