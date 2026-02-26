import logging
from rest_framework import status
from lib.exception_handling import StandardException

logger = logging.getLogger(__name__)


def account_opening_success_sms_template(sms_payload):
    try:
        logger.info(f"sms_payload : {sms_payload}")
        message = f'Welcome to HFC Ltd. Your new account {sms_payload["account_number"]} is ready. Deposit now via M-Pesa using Paybill number 100400, followed by your account number.'
        return message
    except Exception as e:
        logger.exception(f"Exception occurred account opening success template : UnHandled Exception : {e}")
        raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
