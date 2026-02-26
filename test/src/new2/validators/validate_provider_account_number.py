from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETRIES_LIMIT = 3
# Regex: string must be 6–18 chars, only letters and digits
ACCOUNT_REGEX = r"^(?P<main>[A-Za-z0-9]{6,18})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class AccountNumberValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):

        user_account = re.sub(r"[-_. ]", "", self.value)  # strip separators
        slot_account = ""

        if user_account.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            logger.info("User aborted account number entry.")
            await self.validation_failure(flow_end_utter="utter_service_cancel", flow_end=True)

        else:
            match = re.search(ACCOUNT_REGEX, user_account)
            if match:
                slot_account = match.group("main")
                logger.debug(f"Valid Account Number Detected: {slot_account}")
            else:
                slot_account = ""
                logger.warning("Invalid Account Number format entered.")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_invalid_account_number",
                    max_retries_reached_utter="utter_max_retries_reached_account_number"
                )

        # Save slots
        self.slots["slot_provider_account_number"] = slot_account
        self.slots["slot_provider_account_number_masked"] = (
            "XXX XXX " + str(slot_account)[-4:] if slot_account else ""
        )