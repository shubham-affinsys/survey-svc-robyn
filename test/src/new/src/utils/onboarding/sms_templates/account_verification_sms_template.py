import logging
from rest_framework import status
from lib.exception_handling import StandardException

logger = logging.getLogger(__name__)


def account_verification_sms_template(sms_payload):
    try:
        message = f'Dear {sms_payload["customer_name"]}, your HFC Ltd account application is pending further verification. We will update you once the process is complete. Thank you for your patience.'
        return message
    except Exception as e:
        logger.exception(f"Exception occurred account verification template : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
