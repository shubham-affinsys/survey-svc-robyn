#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Cardsofferimage(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    response = self.call_api(api_name = "Cards offer image")
    if response.status_code == 200:
        self.slots[""] = {"path":response.json().get("result")}

