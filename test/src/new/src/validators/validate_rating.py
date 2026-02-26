from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re
MAX_RETIRES_LIMIT=2
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

def is_int(value):
    try:
        int(value)
        return True
    except (ValueError, TypeError):
        return False
    
class ValidateRating(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    logging.debug("Response validator triggered...")
    user_input = self.value
    logger.debug(f"User input: {user_input}")
    
    slot_abort = "no"
    slot_user_response = ""

    if user_input.strip().lower() == "cancel":
        logger.debug("user cancelled...")
        await self.validation_failure(flow_end_utter = "utter_cancel",flow_end=True)
        slot_abort = "yes"
    else: 
        is_valid = True
        if is_int(user_input):
            rating = int(user_input)
            if 1 <= rating <= 5:
                slot_user_response = rating
                is_valid = True
                
            else:
                is_valid = False
                logging.debug("invalid input1")
        else:
            is_valid = False
            logging.debug("invalid input2")

    if not is_valid:
        slot_abort = "yes"
        slot_user_response = ""

        await self.validation_failure(
            max_retries = MAX_RETIRES_LIMIT,
            validation_failure_utter = "utter_invalid_rating",
            max_retries_reached_utter = "utter_max_retries",
        )
        logging.error("validation faliure2")

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_user_response"] = slot_user_response