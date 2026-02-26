#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots["slot_beneficiary_name_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_beneficiary_name") 
    }]

    self.slots["slot_beneficiary_nick_name_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_beneficiary_nick_name") 
    }]

    self.slots["slot_beneficiary_phone_number_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_beneficiary_phone_number") 
    }]

    self.slots["slot_beneficiary_ifsc_code_payload"] = [{
      "title" : "No Change",
      "type" : "payload",
      "payload" : self.slots.get("slot_beneficiary_ifsc_code") 
    }]

    self.slots["slot_beneficiary_extra_data"] = "👉 If you don’t want to change this, simply click “No Change”."