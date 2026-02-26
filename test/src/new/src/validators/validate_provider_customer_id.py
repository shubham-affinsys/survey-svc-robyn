from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

MAX_RETIRES_LIMIT = 3
CID_REGEX = r"^(?P<main>\d{10})$"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
class AgentGuestMobileValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_cid = re.sub(r"[-_. ]", "", self.value)
        slot_cid = ""

        if user_cid.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            await self.validation_failure(flow_end_utter = "utter_service_cancel", flow_end = True)

        else:
            if len(re.findall(CID_REGEX, user_cid)) == 1:
                slot_cid = re.search(CID_REGEX, user_cid).group("main")
            else:
                slot_cid = ""
                await self.validation_failure(
                    max_retries = MAX_RETIRES_LIMIT,
                    validation_failure_utter = "utter_invalid_cid",
                    max_retries_reached_utter = "utter_max_retries_reached_cid"
                )

        self.slots["slot_provider_customer_id"] = slot_cid