#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class MaxSalaryAdvanceImage(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    response = self.call_api(api_name = "Max Salary Advance Image")
    if response.status_code == 200:
        self.slots["slot_image_url"] = {"path":response.json().get("result")}

