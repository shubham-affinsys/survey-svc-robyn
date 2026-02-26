import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
from requests import request
import json

class CategoryWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In get labels wrapper .....")
        # res_status = ""
        slot_abort = "no"
        res_status = {}
        slot_category_details = ""
        self.slots["slot_counter_sw"] = 0
        slot_display_label_list = self.slots.get("slot_display_label_list")
        logger.debug("calling get labels api ...")
        try:
            response = self.call_api(api_name="API_INT_complaint_label")
            slot_api_response = response
            logger.debug(f"The response is {slot_api_response}")
            if response.status_code == 200:
                res_status = {
                    "status": "success",
                    "response_text": json.loads(response.text),
                }
                slot_label_details = res_status.get("response_text")
                self.slots["slot_label_details"] = slot_label_details
                if not slot_label_details:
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
            if slot_abort == "no":
                slot_label = self.slots.get("slot_label", "issue")
                slot_complaint_label_details = [i for i in slot_label_details if i.get("name") == slot_label]
                self.slots["slot_complaint_label_details"] = slot_complaint_label_details
                slot_display_label_list = [{"title": i.get("value"),
                                            "type": "payload",
                                            "payload": i.get("label_id")} for i in slot_complaint_label_details]
                self.slots["slot_display_label_list"] = slot_display_label_list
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
        self.slots["slot_abort"] = slot_abort