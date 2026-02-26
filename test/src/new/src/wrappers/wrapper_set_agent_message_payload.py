#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    message = self.slots.get("slot_agent_guest_message", "")
    if message.startswith("https://") or message.startswith("http://"):
      self.slots["slot_agent_guest_message_payload"] = {
          "channel_id": self.slots.get("channel_id"),
          "channel_name": self.slots.get("channel_code"),
          "message": "",
          "minio_path": message,
          "tenant": self.slots.get("tenant") 
      }
    else:
        self.slots["slot_agent_guest_message_payload"] = {
          "channel_id": self.slots.get("channel_id"),
          "channel_name": self.slots.get("channel_code"),
          "message": message,
          "tenant": self.slots.get("tenant")
        }