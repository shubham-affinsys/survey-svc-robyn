from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
NAME_REGEX = r"^(?P<main>[A-Za-z][A-Za-z\s\-']{1,49})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class AgentGuestnameValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_name = (self.value).strip()
        slot_name = ""

        if user_name.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)

        else:
            if len(re.findall(NAME_REGEX, user_name)) == 1:
                slot_name = re.search(NAME_REGEX, user_name).group("main")
            else:
                slot_name = ""
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_name",
                    max_retries_reached_utter = "utter_max_retries_reached_name"
                )

        if slot_name == "":
            slot_name = None
        self.slots["slot_agent_guest_name"] = slot_name