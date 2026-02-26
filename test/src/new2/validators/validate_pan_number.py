#validator
from core.utils import validators
import re

MAX_RETRIES = 3
PAN_REGEX = r"(?P<main>(^[A-Z]{5}[0-9]{4}[A-Z]{1}$))"

class Validator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    user_input = self.value.strip().upper()
    slot_pan_number = ""
    slot_abort = "no"

    if user_input == "cancel" or user_input == "exit":
      slot_abort = "yes"
      await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

    else:
      if len(re.findall(PAN_REGEX, user_input)) == 1:
        slot_pan_number = re.search(PAN_REGEX, user_input).group("main")
        slot_abort = "no"
      else:
        slot_abort = "yes"
        slot_pan_number = ""
        await self.validation_failure(max_retries=MAX_RETRIES, validation_failure_utter="utter_invalid_pan_number", max_retries_reached_utter='utter_max_retries')

    
    self.slots["slot_abort"] = slot_abort
    self.slots["slot_pan_number"] = slot_pan_number