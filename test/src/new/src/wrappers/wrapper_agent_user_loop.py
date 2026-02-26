#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    
    self.slots["slot_ask_input"] = "no"
    
    agent_to_execute = self.slots["agent"]
    TENANT = self.channel.tenant
    self.channel.value = self.slots.get("slot_user_input")

    from core.utils.misc import invoke_client_package
    await invoke_client_package(f"client_metadata.{TENANT}.src.agents.{agent_to_execute}",name="agent",channel=self.channel)
    from ..utils.botengine_tools import get_user_input_state
    
    if get_user_input_state():

        self.slots["slot_ask_input"] = "yes"