from core.utils import validators

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class Priority(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        logger.debug("Priority validator triggered...")
        user_input = str(self.value)
        logger.debug(f"User input : {user_input}")
        MAX_RETRIES_LIMIT = self.slots.get("MAX_RETRIES_LIMIT", 3)    
        # current_intent = await self.get_intent(self.value)
        current_intent = user_input.lower()
        logger.debug(f"user intent ================> {current_intent}")
        slot_account_number = ""
        if current_intent.lower() in ["cancel", "no"]:
            logger.debug("user cancelled...")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "User Aborted", "User Cancelled"
            )
            await self.validation_failure(
                flow_end_utter="utter_cancelled", flow_end=True
            )
        else:
            if user_input.upper() in ["HIGH", "MEDIUM", "LOW"]:
                slot_label= user_input
                self.slots["slot_label"] = slot_label
            else:
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_priority",
                    max_retries_reached_utter="utter_max_retries",
                )