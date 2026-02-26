# import logging
# from rest_framework import status
# from lib.exception_handling import StandardException
# from ...config.journey_config import BANK_LOCATION

# logger = logging.getLogger(__name__)


# def get_customer_email_template(email_payload):
#     try:
#         message = f"""
#         Your account {email_payload['account_number']} is now open, in the name of {email_payload['customer_name']}. Further, your branch code is {email_payload['branch_code']} and the SWIFT code <br>
#         for First Capital Bank is FRCGZMLU. Should you require an official confirmation letter for your account, please contact <br>
#         your branch or direct your request to your Business Banker / Relationship Manager. <br>
#         Thank you for choosing First Capital Bank - {BANK_LOCATION}
#          <br> <br> <br> <br>"""
#         return message
#     except Exception as e:
#         logger.exception(f"Exception occurred (get_customer_email_template) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
