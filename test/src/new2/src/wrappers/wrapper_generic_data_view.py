#wrapper
from core.utils import wrappers
import logging, json
from ..utils.profile_db import get_attributes

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class Wrapper(wrappers.BaseWrapper):    
  async def __call__(self, *args, **kwargs):
    try:
        logger.debug("calling get attributes function................")
        response = get_attributes(self.slots.get("tenant"),self.slots.get("channel_id"),self.slots.get("channel_code"))
        if response:
            logger.debug(f"response get_attributes ................{response}")
            self.slots["slot_internal_auth_api_response"]= response
            self.slots["slot_internal_auth_api_response_old"] = response
            self.slots["bb_db_res"] = response
            self.slots["api_status_code"] = 200
        else:
            logger.exception("response from get attributes function is None")
            response = {}
            response["detail"] = "entry not found"
            self.slots["slot_internal_auth_api_response"]= response
            self.slots["slot_internal_auth_api_response_old"] = response  
            self.slots["bb_db_res"] = response
            self.slots["api_status_code"] = 400     
    except Exception as e:
        logger.exception("Exception : %s", str(e))
                

        
    # try:
    #     logger.debug("calling generic data view api................")
    #     response = self.call_api(api_name="Generic Data View")
    #     if response.status_code in [200,201]:
    #         logger.debug("called api ................")
    #         response = json.loads(response.text)
    #         logger.debug(f"response ................{response}")
    #         logger.debug(f'profile response ................{response.get("attr_value")}')
    #         # self.slots["slot_internal_auth_api_response"]= json.loads(response.get("attr_value"))
    #         if response.get("attr_value") == "":
    #             response["detail"] = "entry not found"
    #             self.slots["slot_internal_auth_api_response"]= response
    #         else:  
    #             self.slots["slot_internal_auth_api_response"]= response.get("attr_value")
    #             self.slots["slot_internal_auth_api_response_old"] = response.get("attr_value")
    #     else:
    #         logger.exception("Status code other than 200 or 201")
    #         response = json.loads(response.text)
    #         response["detail"] = "entry not found"
    #         self.slots["slot_internal_auth_api_response"]= response
    #         # self.slots["api_status_code"] = 400
                      
    # except Exception as e:
    #     logger.exception("Exception : %s", str(e))
    #     await self.dispatcher.utter_template("Utter failed to fetch")
