from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETRIES_LIMIT = 3
IFSC_REGEX = r"^(?P<main>[A-Z]{4}0[A-Z0-9]{6})$"   # IFSC format

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class IFSCCodeValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):

        user_ifsc = re.sub(r"[-_. ]", "", self.value).upper()
        slot_ifsc = ""

        logger.debug(f"Validating IFSC Code: Raw Input = {self.value}, Cleaned = {user_ifsc}")

        # If user cancels
        if user_ifsc.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            logger.info("User aborted IFSC entry.")
            await self.validation_failure(flow_end_utter="utter_service_cancel", flow_end=True)

        else:
            # Check against IFSC regex
            if len(re.findall(IFSC_REGEX, user_ifsc)) == 1:
                slot_ifsc = re.search(IFSC_REGEX, user_ifsc).group("main")
                logger.debug(f"Valid IFSC Code Detected: {slot_ifsc}")
            else:
                slot_ifsc = ""
                logger.warning("Invalid IFSC Code format entered.")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_invalid_ifsc",
                    max_retries_reached_utter="utter_max_retries_reached_ifsc"
                )

        # Save final result in slot
        self.slots["slot_beneficiary_ifsc_code"] = slot_ifsc