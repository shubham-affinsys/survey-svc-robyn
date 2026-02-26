#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class CardsOfferImageNew(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    response = self.call_api(api_name = "Cards Offer Image New")
    if response.status_code == 200:
        self.slots["picsum_res"] = {"path":response.json().get("result")}

