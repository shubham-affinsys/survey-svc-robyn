#validator
from core.utils import validators
from django.core.exceptions import ValidationError
# from ..utils.params_config import MAX_RETRIES_LIMIT
import logging
import re
MAX_RETRIES_LIMIT=3
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

RMN_REGEX =  r"^[0-9]{12}$"

class MobileValidator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    # Logging validator start
    logging.debug("validator triggered...")
    user_input = self.value
    user_input = re.sub(r"\D", "", user_input)
    logger.debug(f"User input: {user_input}")

    # Get user intent
    current_intent = self.value
    logger.debug(f"user intent ================> {current_intent}")

    # Initialize slot variables
    slot_abort = "no"
    slot_mobile_number = ""

    # Handle User cancel input
    if current_intent.lower() == "cancel":
        logger.debug("user cancelled...")
        # Log Transcation stage
        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response","User Aborted","User Cancelled")
        await self.validation_failure(flow_end_utter = "cancel",flow_end=True)
        slot_abort = "yes"
    else:
        logger.debug(f"if case User input: {user_input}")
        # Extract user data using regex
        regex_pattern = RMN_REGEX
        if re.match(RMN_REGEX, user_input):
            slot_mobile_number = user_input
            logger.debug(f"slot_mobile_number: {slot_mobile_number}")
            slot_abort = "no"
            logger.debug(f"User input: {user_input}")
        # No valid data found . procced with retry
        else:
            logger.debug(f"else case User input: {user_input}")
            slot_abort = "yes"
            slot_mobile_number = ""
            await self.validation_failure(
                max_retries = MAX_RETRIES_LIMIT,
                validation_failure_utter = "utter_invalid_number",
                max_retries_reached_utter = "utter_max_retries",
            )
            logging.error("validation faliure")
        # Store the slot variables
        logger.debug(f"final User input: {user_input}")
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_mobile_number"] = slot_mobile_number