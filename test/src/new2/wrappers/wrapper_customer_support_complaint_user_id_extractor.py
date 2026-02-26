# wrapper
from core.utils import wrappers
import logging
import json

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper_customer_support_complaint_user_id_extractor: Fetching User ID...")

        slot_abort = "no"
        status = "error"
        user_id = None
        api_response = {}
        
        try:
            logger.debug("Calling API_INT_CUSTOMER_SUPPORT_GET_COMPLAINT_USER_DETAILS...")
            response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_GET_COMPLAINT_USER_DETAILS")
            status_code = response.status_code

            logger.debug(f"API response: {response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code in [200, 201]:
                logger.debug(f"In Status Code 200 or 201")
                api_response = {
                    "status" : "success",
                    "data" : json.loads(response.text)
                }
                if api_response.get("data"):
                    user_id = api_response.get("data")[0].get("user_id")
                status = "success"
            else:
                slot_abort = "yes"

        except Exception as e:
            logger.error(f"Exception occurred: {e}")
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
            slot_abort = "yes"
            status = "error"

        logger.debug(f"User ID : {user_id}")
        self.slots["slot_complaint_user_id"] = user_id
        self.slots["slot_complaint_status"] = status
        self.slots["slot_complaint_user_details"] = api_response

        logger.info("Completed wrapper: wrapper_customer_support_complaint_user_id_extractor.")