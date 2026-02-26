from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
OTP_REGEX = r"(?P<main>^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$)"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class OTPValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_otp = self.value
        slot_otp = ""
        same = "error"

        if user_otp.lower() in ["cancel", "no", None, "exit", "abot", "end", "discontinue"]:
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)
            same = "abort"
        
        elif user_otp.lower() == "resend":
            same = "resend"
            
        elif user_otp.lower() == "another":
            same = "other"

        else:
            if len(re.findall(OTP_REGEX, user_otp)) == 1 and str(user_otp) == str(self.slots.get("slot_bot_otp")):
                slot_rmn = re.search(OTP_REGEX, user_otp).group("main")
                same = "success"
            else:
                slot_otp = ""
                same = "error"
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_email",
                    max_retries_reached_utter = "utter_max_retries_reached_otp"
                )

        self.slots["slot_otp"] = slot_otp
        self.slots["slot_otp_status"] = same