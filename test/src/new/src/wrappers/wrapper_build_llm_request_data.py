#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
from channels_interface.controllers.utils import get_channel_object
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    enable_tts = True if getattr(self.channel,"request_type",None) == "voice" else False
    slot_llm_request_data = {
        "service_name": "chatbot",
        "query": {
            "Question": self.slots.get("original_message")
        },
        "params": {},
        "channel_id": self.slots.get("channel_id"),
        "channel_code": self.slots.get("channel_code"),
        "session_id": self.slots.get("slot_session_id"),
        "message_id": self.channel.get_message_id(),
        "enable_tts": enable_tts
    }

    slot_llm_conversation_summary =  self.slots.get("slot_llm_conversation_summary") if self.slots.get("slot_llm_conversation_summary") else {}
    intent_dict = slot_llm_conversation_summary.get("intent")
    if not intent_dict:
        intent_name=""
    else:
        intent_name,intent_score = next(iter(intent_dict.items()))
        if intent_name=="fallback":
            intent_name=""
    intent_name = ""
    slot_llm_conversation_summary['intent'] = intent_name
    slot_llm_request_data.update(slot_llm_conversation_summary)
    self.slots['slot_llm_request_data'] = slot_llm_request_data
    print(slot_llm_request_data)