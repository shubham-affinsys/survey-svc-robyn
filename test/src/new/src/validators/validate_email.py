#validator
from core.utils import validators
from django.core.exceptions import ValidationError
# from ..utils.params_config import MAX_RETRIES_LIMIT
import logging
import re
MAX_RETRIES_LIMIT=3
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

EMAIL_REGEX = r'^(?!.*\.\.)[a-zA-Z0-9._%+-]{1,64}@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


class EmailValidator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    # Logging validator start
    logging.debug("EmailValidator triggered...")
    user_input = self.value
    logger.debug(f"User input: {user_input}")

    # Get user intent
    current_intent = self.value
    logger.debug(f"user intent ================> {current_intent}")

    # Initialize slot variables
    slot_abort = "no"
    slot_email = ""

    # Handle User cancel input
    if current_intent.lower() == "cancel" or current_intent.lower() == "exit" or current_intent.lower()=="annuleer":
        logger.debug("user cancelled...")
        # Log Transcation stage
        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response","User Aborted","User Cancelled")
        slot_abort = "yes"
        await self.validation_failure(flow_end_utter = "cancel",flow_end=True)
    else:
        logger.debug(f"if case User input: {user_input}")
        # Extract user data using regex
        regex_pattern = EMAIL_REGEX
        if re.match(EMAIL_REGEX, user_input):
            slot_email = user_input
            logger.debug(f"slot_email: {slot_email}")
            slot_abort = "no"
            logger.debug(f"User input: {user_input}")
        # No valid data found . procced with retry
        else:
            logger.debug(f"else case User input: {user_input}")
            slot_abort = "yes"
            slot_email = ""
            await self.validation_failure(
                max_retries = MAX_RETRIES_LIMIT,
                validation_failure_utter = "utter_invalid_email",
                max_retries_reached_utter = "utter_max_retries",
            )
            logging.error("validation faliure")
        # Store the slot variables
        logger.debug(f"final User input: {user_input}")
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_email"] = slot_email