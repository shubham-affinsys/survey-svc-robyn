from core.utils import validators
import re

MAX_RETRIES = 3
EMAIL_REGEX = r"(?P<main>^[a-zA-Z0-9._%+-]+@gmail\.com$)"

class Validator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_input = self.value

        if user_input.lower() in ["cancel", "exit"]:
            self.slots["slot_abort"] = "yes"
            await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)
            return

        match = re.search(EMAIL_REGEX, user_input)
        if match:
            self.slots["slot_user_email"] = match.group("main")
            self.slots["slot_abort"] = "no"
        else:
            self.slots["slot_user_email"] = ""
            self.slots["slot_abort"] = "yes"
            await self.validation_failure(
                max_retries=MAX_RETRIES,
                validation_failure_utter="utter_invalid_email",
                max_retries_reached_utter="utter_max_retries"
            )
            return