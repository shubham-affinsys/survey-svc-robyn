#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    # the prefix url is wrong, the url is hardcoded in backend so changing it 
    
    suffix = self.slots["slot_change_pin_response"]["change_password_url"][51:]
    self.slots["slot_change_pin_link"] = self.slots["CHANGE_PIN_URL"] + suffix # getting the change pin url for journey config