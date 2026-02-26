import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
from requests import request
import json

class CategoryWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In fetch complaint categories wrapper .....")
        # res_status = ""
        slot_abort = "no"
        res_status = {}
        slot_category_details = ""
        slot_selected_category_list = self.slots.get("slot_selected_category_list")
        logger.debug("calling get categories api ...")
        try:
            if not slot_selected_category_list:
                response = self.call_api(api_name="API_INT_complaint_category")
                slot_api_response = response
                logger.debug(f"The response is {slot_api_response}")
                if response.status_code == 200:
                    res_status = {
                        "status": "success",
                        "response_text": json.loads(response.text),
                    }
                    slot_category_details = res_status.get("response_text")
                    self.slots["slot_category_details"] = slot_category_details
                    if not slot_category_details:
                        slot_abort = "yes"
                        self.slots["slot_abort"] = "yes"
                        await self.dispatcher.utter_template("utter_empty_response")
                else:
                    logger.info("status code... " + str(response.status_code))
                    res_status = {
                        "status": "error",
                        "utter": "utter_status_not_200_error",
                        "log_message": "5" + " : " + str(response.status_code),
                    }
                    slot_abort = "yes"
                    await self.dispatcher.utter_template("utter_status_not_200_error")
            else:
                slot_category_details = slot_selected_category_list
            if slot_abort == "no":
                slot_num_category = len(slot_category_details)
                self.slots["slot_num_category"] = slot_num_category
                
                if slot_num_category == 0:
                    slot_abort = "yes"
                    self.slots["slot_final_log_to_producer"] = self.log_stage(
                        "Final Response", "System Aborted", "System Cancelled"
                    )
                else:
                    slot_categories_list = [
                        (j.get("category_name"), j.get("category_name"))
                        for i,j in enumerate(slot_category_details)
                    ]
                    slot_display_category_list = [
                        {
                            "title": i[0],
                            "type": "payload",
                            "payload":i[1]
                        }
                        for i in slot_categories_list
                    ]
                    self.slots["slot_display_category_list"] = slot_display_category_list
                    self.slots["slot_categories_list"] = slot_categories_list
        except request.exceptions.ConnectionError:
            logger.exception("VPN Connectivity Lost....")
            slot_abort = "yes"
            res_status = {
                "status": "error",
                "utter": "utter_vpn_down",
                "log_message": 9,
            }
            await self.dispatcher.utter_template("utter_vpn_down")

        except request.exceptions.Timeout:
            logger.exception("Request timedout.... ")
            slot_abort = "yes"
            res_status = {
                "status": "error",
                "utter": "utter_api_timedout",
                "log_message": 9,
            }
            await self.dispatcher.utter_template("utter_api_timedout")

        except Exception as e:
            logger.info("Exception... ", str(e))
            slot_abort = "yes"
            res_status = {
                "status": "error",
                "utter": "utter_uncaught_exception",
                "log_message": "6" + " : " + str(e)[:150],
            }
            await self.dispatcher.utter_template("utter_uncaught_exception")
        self.slots["slot_category_details"] = slot_category_details
        self.slots["slot_abort"] = slot_abort
        self.slots["res_status"] = res_status