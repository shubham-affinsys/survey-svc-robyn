#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    logger.debug("In (wrapper_insurance_application_status) parsing the data of insurance application status API....")

    response = self.slots["slot_insurance_app_status_res"]

    logger.debug(f"API STATUS CODE: {self.slots['api_status_code']}")
    logger.debug(f"API RESPONSE: {response}")

    status_history = response["application"].get("status_history")
    tracker = ""
    for i, step in enumerate(status_history, 1):
      tracker += f"{i}️⃣ {step['status']} — {step['date']}\n"

    
    self.slots["slot_insurance_status_history"] = tracker