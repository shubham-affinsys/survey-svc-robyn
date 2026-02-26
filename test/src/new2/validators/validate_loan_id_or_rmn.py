#validator
from core.utils import validators
import re
import logging

logger = logging.getLogger(__name__)

MAX_RETRIES = 3
LOANID_REGEX = r"(?P<main>(^LN\d{4}$))"
RMN_REGEX = r"(?P<main>(^(?:\+91|91)?[6-9]\d{9}$))"

class Validator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    user_input = self.value
    logger.info(f"Validator triggered with user_input: {user_input}")
    
    slot_user_rmn = ""
    slot_user_loanId = ""
    slot_abort = "no"

    if user_input.lower() in ["cancel", "exit"]:
        logger.info("User requested to cancel or exit.")
        await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)
        slot_abort = "yes"

    else:
        if len(re.findall(RMN_REGEX, user_input)) == 1:
            slot_user_rmn = re.search(RMN_REGEX, user_input).group("main")
            logger.info(f"Valid RMN detected: {slot_user_rmn}")
            slot_abort = "no"

        elif len(re.findall(LOANID_REGEX, user_input)) == 1:
          slot_user_loanId = re.search(LOANID_REGEX, user_input).group("main")
          logger.info(f"Valid LOAN ID detected: {slot_user_loanId}")
          slot_abort = "no"
        else:
            logger.warning("Invalid RMN entered.")
            slot_abort = "yes"
            slot_user_rmn = ""
            slot_user_loanId = ""
            await self.validation_failure(
                max_retries=MAX_RETRIES, 
                validation_failure_utter="utter_invalid_rmn_or_loanid", 
                max_retries_reached_utter="utter_max_retries"
            )

    self.slots["slot_user_rmn"] = slot_user_rmn
    self.slots["slot_user_loanId"] = slot_user_loanId
    self.slots["slot_abort"] = slot_abort

    logger.info(f"Validation complete. Slots: RMN={slot_user_rmn}, LOANID={slot_user_loanId}, Abort={slot_abort}")