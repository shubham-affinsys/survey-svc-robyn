import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
from requests import request
import json

class GetTickets(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In create ticket wrapper .....")
        # res_status = ""
        slot_abort = "no"
        res_status = {}
        slot_category_details = ""
        logger.debug("calling get tickets api ...")
        try:
            response = self.call_api(api_name="API_INT_get_tickets")
            slot_api_response = response
            logger.debug(f"The response is {slot_api_response}")
            if response.status_code == 200:
                res_status = {
                    "status": "success",
                    "response_text": json.loads(response.text),
                }
                slot_ticket_details = res_status.get("response_text")
                self.slots["slot_ticket_details"] = slot_ticket_details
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
                slot_ticket_id_list = [(str(ticket.get("id")), str(ticket.get("srn"))) for ticket in slot_ticket_details]
                self.slots["slot_ticket_id_list"] = slot_ticket_id_list
                self.slots["slot_ticket_id_display"] = [{"title": ticket_id[1],
                                    "type": "payload",
                                    "payload": ticket_id[0]} for ticket_id in slot_ticket_id_list]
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