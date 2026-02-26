#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    suffix = self.slots["slot_reset_pin_response"]["reset_password_url"][51:]
    self.slots["slot_reset_pin_link"] = self.slots["FORGET_PIN_URL"] + suffix