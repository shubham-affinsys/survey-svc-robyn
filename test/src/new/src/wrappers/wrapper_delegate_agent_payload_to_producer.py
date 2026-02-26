#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots["slot_delegate_agent_payload_to_producer"] = {
        "type" : "handoff",
        "user_name" : self.slots.get("slot_agent_guest_name"),
        "channel_id" : self.slots.get("channel_id"),
        "channel_code" : self.slots.get("channel_code"),
        "skill" : self.slots.get("slot_lang", "en"),
        "message" : "A Customer want your help...",
        "tenant" : self.slots.get("tenant")
    }