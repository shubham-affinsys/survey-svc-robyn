#validator
from core.utils import validators
import logging
import re

logger = logging.getLogger(__name__)

MAX_RETIRES_LIMIT=3
OTP_REGEX =  r"(?P<main>^\d{6}$)"

class MobileValidator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    user_input = self.value.lower()
    logger.info(f"Validator triggered with user_input: {user_input}")

    slot_abort = "no"
    slot_rmn_otp = ""


    # Handle User cancel input
    if user_input == "cancel" or user_input == "exit" :
        logger.info("User requested to cancel or exit.")
        await self.validation_failure(flow_end_utter = "utter_cancelled",flow_end=True)
        slot_abort = "yes"
    elif user_input == "resend":
        logger.info("User requested to resend the OTP.")
        slot_rmn_otp = "resend"
    else:
        regex_pattern = OTP_REGEX
        if len(re.findall(regex_pattern,user_input))==1:
            slot_otp = re.search(regex_pattern,user_input).group("main")
            # logger.info(f"Valid OTP detected: {slot_otp}")
            slot_abort = "no"
        else:
            logger.warning("Invalid OTP entered.")
            slot_abort = "yes"
            slot_rmn_otp = ""
            await self.validation_failure(
                max_retries = MAX_RETIRES_LIMIT,
                validation_failure_utter = "utter_invalid_otp",
                max_retries_reached_utter = "utter_max_retries",
            )
      
    self.slots["slot_abort"] = slot_abort
    self.slots["slot_rmn_otp"] = slot_rmn_otp

    logger.info(f"Validation complete. Abort={slot_abort}")