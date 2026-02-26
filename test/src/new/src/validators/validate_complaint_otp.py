from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
OTP_REGEX = r"^(?P<main>\d{6})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class ComplaintMobileValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_otp = self.value
        slot_otp = ""
        status = "fail"

        if user_otp.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            status = "abort"
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)

        else:
            if len(re.findall(OTP_REGEX, user_otp)) == 1 and str(user_otp) == str(self.slots.get("slot_complaint_bot_generated_otp")):
                slot_otp = re.search(OTP_REGEX, user_otp).group("main")
                status = "pass"
            else:
                slot_otp = ""
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_otp",
                    max_retries_reached_utter = "utter_max_retries_reached_otp"
                )

        self.slots["slot_otp_complaint"] = slot_otp
        self.slots["slot_complaint_status"] = status