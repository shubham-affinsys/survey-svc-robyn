#validator
from core.utils import validators
from django.core.exceptions import ValidationError
import logging
logger = logging.getLogger(__name__)
class Validator(validators.BaseValidator):
  async def __call__(self, *args, **kwargs):
    user_input = self.value

    if user_input.lower() == "cancel":
      await self.validation_failure(flow_end_utter="cancel", flow_end=True)