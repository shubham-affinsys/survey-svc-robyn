#validator
from core.utils import validators
import logging

logger = logging.getLogger(__name__)

MAX_RETRIES = 3

class Validator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):

    logger.info("In (validate_email_otp) verify the email otp...")

    user_input = str(self.value)
    otp = self.slots["slot_email_otp"]

    slot_abort = "no"
    slot_is_otp = ""

    if user_input == "cancel" or user_input == "exit":
        await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)
        slot_abort = "yes"

    elif user_input == "resend" or user_input == "other":
        slot_is_otp = user_input
    else:
      if user_input == otp:
        slot_abort = "no"
        slot_is_otp = "yes"
      else:
        await self.validation_failure(max_retries=MAX_RETRIES, validation_failure_utter="utter_invalid_otp", max_retries_reached_utter="utter_max_retries")

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_is_otp"] = slot_is_otp