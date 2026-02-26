#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
from channels_interface.controllers.utils import get_channel_object
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots['slot_msg_id']=self.channel.get_message_id()