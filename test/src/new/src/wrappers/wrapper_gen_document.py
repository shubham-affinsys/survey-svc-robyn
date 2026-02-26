#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.debug("inside wrapper_gen_document..")

    slot_cp_desc = self.slots.get("slot_cp_desc")
    slot_company = self.slots.get("slot_company")


    slot_create_policy_payload = {   
            "policy_name":slot_company,
            "policy_data":slot_cp_desc,
            "source":"generated",
            "category":"cp",
            "is_new":True,
            "edited":False,
            "company_name":slot_company
        }

    logger.info(f"slot_create_policy_payload :{slot_create_policy_payload}")
    self.slots["slot_create_policy_payload"] = slot_create_policy_payload
    
    response = self.call_api(api_name = "API_INT_create_policy")

    logger.info(f"API_INT_create_policy response: {API_INT_create_policy}")
    

    print("-"*100)