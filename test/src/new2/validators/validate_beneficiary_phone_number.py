from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
RMN_REGEX = r"^(?P<main>\d{10})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class AgentGuestMobileValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_rmn = re.sub(r"[-_. ]", "", self.value)
        slot_rmn = ""

        if user_rmn.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)

        else:
            if len(re.findall(RMN_REGEX, user_rmn)) == 1:
                slot_rmn = re.search(RMN_REGEX, user_rmn).group("main")
            else:
                slot_rmn = ""
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_rmn",
                    max_retries_reached_utter = "utter_max_retries_reached_rmn"
                )

        self.slots["slot_beneficiary_phone_number"] = slot_rmn