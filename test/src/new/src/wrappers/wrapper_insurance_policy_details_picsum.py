#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    response = self.slots["slot_policy_details_res"]
    policy = response["policy"][0]
    slot_picsum_data = policy

    slot_picsum_link = None
    self.slots["slot_picsum_template"] = "insurance_policy_details_picsum"
    self.slots["slot_picsum_data"] = slot_picsum_data

    try:

      picsum_api_response = self.call_api(api_name="API_INT_generate_picsum")
      response = picsum_api_response.json()

      logger.debug(f"PICSUM API RESPONSE: {response}")

      picsum_api_status = picsum_api_response.status_code

      logger.debug(f"PICSUM API STATUS: {picsum_api_status}")
      if picsum_api_status in [200, 201]:
        if response.get("result"):
            logger.debug(f"PICSUM LINK: {response['result']}")
            slot_picsum_link = response["result"]

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")


    self.slots["slot_picsum_link"] = slot_picsum_link