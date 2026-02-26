from core.utils import validators
import logging

# MAX_RETRIES_LIMIT = params_config.MAX_RETRIES_LIMIT
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class cancelorConfirmValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        logger.debug("Cancel or Confirm Validator triggered...")

        user_input = self.value
        logger.debug(f"User input : {user_input}")
        MAX_RETRIES_LIMIT = self.slots.get("MAX_RETRIES_LIMIT", 3)
        slot_loop_back = self.slots.get("slot_loop_back", 0)
        # current_intent = await self.get_intent(self.value)
        current_intent = str(user_input).lower()
        logger.debug(f"user intent================> {current_intent}")

        if current_intent in ["cancel", "no"]:
            logger.debug("user cancelled...")
            if not slot_loop_back:
                self.slots["slot_final_log_to_producer"] = self.log_stage(
                    "Final Response", "User Aborted", "User Cancelled"
                )
            self.slots["slot_display_label_list"] = None
            await self.validation_failure(flow_end_utter="utter_cancel", flow_end=True)