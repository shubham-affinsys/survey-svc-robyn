import logging
from rest_framework import status
from lib.exception_handling import StandardException

logger = logging.getLogger(__name__)


def account_rejection_sms_template(sms_payload):
    try:
        message = f"Dear {sms_payload['customer_name']}, your HFC Ltd account application was not successful. For more details or assistance, please contact us at 0709438888 "
        return message
    except Exception as e:
        logger.exception(f"Exception occurred account rejection template : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
