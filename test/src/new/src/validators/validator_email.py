from core.utils import validators
import logging
import re
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

MAX_RETRIES_LIMIT = 3


class EmailValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        logger.debug("Email validator triggered...")
        user_input = self.value
        logger.debug(f"EMail input : {user_input}")
        if user_input.lower() == "cancel":
            print("user cancelled...")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "User Aborted", "User Cancelled"
            )
            await self.validation_failure(flow_end_utter="utter_cancel", flow_end=True)
        else:
            email_regex = (
                r"(?P<main>(?<!\d)^\w+([\.+-]?\w+)*@\w+([\.-]?\w+)*(\.\w{2,3})+$(?!\d))"
            )
            if not (re.fullmatch(email_regex, user_input)):
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_invalid_email_id",
                    max_retries_reached_utter="utter_max_retries",
                )
            else:
                self.slots["slot_email"] = user_input