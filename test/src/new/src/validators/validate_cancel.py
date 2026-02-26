#validator
from core.utils import validators
from django.core.exceptions import ValidationError
import logging
logger = logging.getLogger(__name__)

class MobileValidator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    logging.debug("validator triggered...")
    user_input = self.value
    logger.debug(f"User input: {user_input}")

    current_intent = self.value
    logger.debug(f"user intent ================> {current_intent}")

    slot_abort = "no"
    slot_rmn = ""

    if current_intent.lower() == "cancel" or current_intent.lower()=="exit":
        logger.debug("user cancelled...")
        slot_abort = "yes"
        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response","User Aborted","User Cancelled")
        await self.validation_failure(flow_end_utter = "cancel",flow_end=True)