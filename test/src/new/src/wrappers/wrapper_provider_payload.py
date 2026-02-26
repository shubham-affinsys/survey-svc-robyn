#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots["slot_provider_name_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_provider_name") 
    }]

    self.slots["slot_provider_nick_name_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_provider_nick_name") 
    }]

    self.slots["slot_provider_account_number_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_provider_account_number") 
    }]

    self.slots["slot_provider_extra_data"] = "👉 If you don’t want to change this, simply click “No Change”."