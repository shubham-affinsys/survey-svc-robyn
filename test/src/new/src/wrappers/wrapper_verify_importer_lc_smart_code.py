#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    slot_smart_code = self.slots["slot_smart_code"]

    # actual_smart_code = get_smart_code()

    slot_smart_code_verified = "False"

    if slot_smart_code == "123456":
      slot_smart_code_verified = "True"
      
    self.slots["slot_smart_code_verified"] = slot_smart_code_verified

  
  def get_smart_code(self):
    # will call the bank's api for the smart code
    pass