from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
EMAIL_REGEX = r"^(?P<main>[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class AgentGuestEmailValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_email = (self.value).lower()
        slot_email = ""

        if user_email.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)

        else:
            if len(re.findall(EMAIL_REGEX, user_email)) == 1:
                slot_email = re.search(EMAIL_REGEX, user_email).group("main")
            else:
                slot_email = ""
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_email",
                    max_retries_reached_utter = "utter_max_retries_reached_email"
                )
        
        self.slots["slot_agent_guest_email"] = slot_email