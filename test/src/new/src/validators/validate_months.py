#validator
from core.utils import validators
from django.core.exceptions import ValidationError
# from ..utils.params_config import MAX_RETRIES_LIMIT
import logging
import re
MAX_RETIRES_LIMIT=2
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)




class MobileValidator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):

    user_input = self.value

    # Get user intent
    current_intent = self.value
    logger.debug(f"user intent ================> {current_intent}")

    # Initialize slot variables
    slot_abort = "no"
    slot_months = ""

    # Handle User cancel input
    if current_intent.lower() == "cancel" or current_intent.lower()=="exit":
        logger.debug("user cancelled...")
        # Log Transcation stage
        slot_abort = "yes"
        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response","User Aborted","User Cancelled")
        await self.validation_failure(flow_end_utter = "cancel",flow_end=True)
    else:
        logger.debug(f"if case User input: {user_input}")


        if current_intent.isdigit():
            slot_months = current_intent
            logger.debug(f"slot_amount: {slot_months}")
            slot_abort = "no"
        
        else:
            logger.debug(f"else case User input: {user_input}")
            slot_abort = "yes"
            slot_months = ""
            await self.validation_failure(
                max_retries = MAX_RETIRES_LIMIT,
                validation_failure_utter = "utter_invalid_months",
                max_retries_reached_utter = "utter_max_retries",
            )
            logging.error("validation faliure")
        # Store the slot variables
        logger.debug(f"final User input: {user_input}")
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_months"] = slot_months