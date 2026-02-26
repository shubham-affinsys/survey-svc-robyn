# validator
from core.utils import validators
from django.core.exceptions import ValidationError
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

MAX_RETRIES = 3

class Validator(validators.BaseValidator):
    async def __call__(self,*args, **kwargs):

      input_value = self.value.lower()

      slot_abort = "no"
      
      if input_value in ["cancel", "exit"]:
          logger.info(f"User chose to {input_value} instead of entering date.")
          slot_abort = "yes"
          await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

      elif input_value.lower() == "future date":
        try:
          # Strict validation for date
          datetime.strptime(input_value, "%d/%m/%Y")
        except ValueError:
            logger.error(f"Invalid date format: {input_value}")
            slot_abort = "yes"
            await self.validation_failure(
                max_retries=MAX_RETRIES,
                validation_failure_utter="utter_invalid_date_format",
                max_retries_reached_utter="utter_max_retries"
            )

      self.slots["slot_abort"] = slot_abort