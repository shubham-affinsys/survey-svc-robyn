# wrapper
import json
import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class CategoryWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper_customer_support_complaint_get_categories: Fetching complaint categories...")

        status = "error"
        flag = False
        category_details = []
        api_response = {}
        display_category_list = []
        api_response = {}
        categories_list = []
        selected_category_list = self.slots.get("slot_selected_complaint_category_list")

        try:
            if not selected_category_list:
                logger.debug("Calling API_INT_CUSTOMER_SUPPORT_GET_COMPLAINT_CATEGORY...")
                response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_GET_COMPLAINT_CATEGORY")
                status_code = response.status_code

                logger.debug(f"API Response: {response}")
                logger.debug(f"Status Code: {status_code}")

                if status_code == 200:
                    api_response = {
                        "status": "success",
                        "data": json.loads(response.text),
                    }
                    category_details = api_response.get("data", [])

                    if category_details:
                        status = "success"
            else:
                category_details = selected_category_list
                status = "success"

            if status == "success":
                num_category = len(category_details)
                self.slots["slot_num_complaint_category"] = num_category

                if num_category == 0:
                    status = "error"
                    self.slots["slot_final_log_to_producer"] = self.log_stage(
                        "Final Response", "System Aborted", "System Cancelled"
                    )
                else:
                    flag = True
                    categories_list = [
                        (cat.get("category_name"), cat.get("category_name"))
                        for cat in category_details
                    ]
                    display_category_list = [
                        {"title": name, "type": "payload", "payload": payload}
                        for name, payload in categories_list
                    ]
                    

        except Exception as e:
            logger.error(f"Exception occurred: {e}")
            status = "error"

        # Final slot_abort assignment based on status
        slot_abort = "no" if status == "success" else "yes"

        self.slots["slot_complaint_category_details"] = category_details
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_complaint_status"] = status
        self.slots["slot_complaint_category_response"] = api_response
        self.slots["slot_display_complaint_category_list"] = display_category_list
        self.slots["slot_complaint_categories_list"] = categories_list

        logger.info("Completed wrapper: wrapper_customer_support_complaint_get_categories.")