#validator
from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
MAX_TRIES_LIMIT = 3
logger = logging.getLogger(__name__)    

class Validator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):        

    regex = r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[.\-' ]+[A-Za-zÀ-ÖØ-öø-ÿ]+)*$"

    slot_abort = ""

    user_input = self.value
    
    if "cancel" in user_input.lower():
        logger.info("User cancelled...")
        self.slots["slot_final_log_to_producer"] = self.log_stage(
            "Final Response", "User Aborted", "User Cancelled"
        ) 
        slot_abort = "yes"
        self.slots[self.query_slot] = "" 
        await self.validation_failure(flow_end_utter="cancel", flow_end=True)

    elif not re.fullmatch(regex, user_input):
        logger.warning(f"Invalid name entered: {user_input}")
        self.slots[self.query_slot] = ""  
        await self.validation_failure(
            max_retries=MAX_TRIES_LIMIT,
            validation_failure_utter="utter_invalid_name",
            max_retries_reached_utter="utter_max_retries",
        )

    else:
        self.slots[self.query_slot] = user_input