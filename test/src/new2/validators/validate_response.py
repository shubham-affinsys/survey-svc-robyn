#validate_response
from core.utils import validators
from django.core.exceptions import ValidationError
import logging
import re
MAX_RETIRES_LIMIT=3
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class ValidateResponse(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    logging.debug("Response validator triggered...")
    user_input = self.value
    logger.debug(f"User input: {user_input}")
    
    slot_abort = "no"
    slot_answer = ""
    slot_pattern = self.slots.get("slot_pattern",None)

    print(f"slot_pattern_q {slot_pattern}")


    if user_input == "cancel":
        logger.debug("user cancelled...")
        # save response an mark as dropped
        await self.validation_failure(flow_end_utter = "utter_cancel",flow_end=True)
        slot_abort = "yes"
    else:
      is_valid = True
      if slot_pattern:
        regex_pattern = slot_pattern.get("regex")
        slot_feedback = slot_pattern.get("feedback")
        self.slots['slot_feedback_msg'] = slot_feedback

        pattern = re.compile(regex_pattern)
        if bool(pattern.fullmatch(user_input)):
            slot_answer = user_input
            self.slots['slot_pattern'] = None
        else:
            await self.validation_failure(
                max_retries = MAX_RETIRES_LIMIT,
                validation_failure_utter = "utter_invalid_input",
                max_retries_reached_utter = "utter_max_retries",
            )
            logging.error("validation faliure1")

      if not is_valid:
            slot_abort = "yes"
            slot_answer = ""

            await self.validation_failure(
                max_retries = MAX_RETIRES_LIMIT,
                validation_failure_utter = "utter_invalid_input",
                max_retries_reached_utter = "utter_max_retries",
            )
            logging.error("validation faliure2")

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_answer"] = slot_answer
    self.slots['slot_pattern'] = None