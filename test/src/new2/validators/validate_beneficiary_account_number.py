from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETRIES_LIMIT = 3
ACCOUNT_REGEX = r"^(?P<main>\d{6,18})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class AccountNumberValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):

        user_account = re.sub(r"[-_. ]", "", self.value)
        slot_account = ""

        if user_account.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            logger.info("User aborted account number entry.")
            await self.validation_failure(flow_end_utter="utter_service_cancel", flow_end=True)

        else:
            if len(re.findall(ACCOUNT_REGEX, user_account)) == 1:
                slot_account = re.search(ACCOUNT_REGEX, user_account).group("main")
                logger.debug(f"Valid Account Number Detected: {slot_account}")
            else:
                slot_account = ""
                logger.warning("Invalid Account Number format entered.")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_invalid_account_number",
                    max_retries_reached_utter="utter_max_retries_reached_account_number"
                )

        self.slots["slot_beneficiary_account_number"] = slot_account
        self.slots["slot_beneficiary_account_number_masked"] = "XXX XXX " + str(slot_account)[-4:]