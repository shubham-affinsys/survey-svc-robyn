#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class credit_card_initial_offer_picsum(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    response = self.call_api(api_name = "credit_card_initial_offer_picsum")
    if response.status_code == 200:
        self.slots[""] = {"path":response.json().get("result")}

