#agent
from core.utils import agent
import logging
logger = logging.getLogger(__name__)
class Agent(agent.BaseAgent):
  async def __call__(self, *args, **kwargs):
    count = self.slots.get("slot_count",0)
    from ..utils.botengine_tools import ask_user_input

    count += 1

    if count < 4:
      await self.dispatcher.utter_template("utter_ask_loan_tenure")
      ask_user_input()
    
    print("count",count)
    self.slots["slot_count"] = count
    print(self.slots["slot_count"])