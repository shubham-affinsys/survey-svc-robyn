# wrapper
import json
import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class CategoryWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper_customer_support_complaint_get_tickets: Fetching complaint categories...")

        status = "error"
        ticket_details = {}
        api_response = {}
        ticket_id_list = []
        ticket_payload = []

        phone = self.slots.get("slot_complaint_phone_number")
        user_id = self.slots.get("slot_complaint_user_id")
        
        try:
            logger.debug("Calling API_INT_CUSTOMER_SUPPORT_GET_TICKETS...")
            response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_GET_TICKETS")
            status_code = response.status_code

            logger.debug(f"API Response: {response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code == 200:
                api_response = {
                    "status": "success",
                    "data": json.loads(response.text),
                }
                ticket_details = api_response.get("data", [])

                if ticket_details:
                    ticket_id_list = [(str(ticket.get("id")), str(ticket.get("srn"))) for ticket in ticket_details]
                    ticket_payload = [{"title": ticket_id[1],
                                    "type": "payload",
                                    "payload": ticket_id[0]} for ticket_id in ticket_id_list]

                    if len(ticket_payload):
                      status = "success"
                    elif len(ticket_payload) == 0:
                        status = "not found"
                        phone = None
                        user_id = None

        except Exception as e:
            logger.error(f"Exception occurred: {e}")
            phone = None
            user_id = None
            status = "error"

        # Final slot_abort assignment based on status
        slot_abort = "no" if status == "success" else "yes"

        self.slots["slot_complaint_ticket_details"] = ticket_details
        self.slots["slot_complaint_ticket_payload"] = ticket_payload
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_complaint_status"] = status
        self.slots["slot_complaint_ticket_id_list"] = ticket_id_list
        self.slots["slot_complaint_phone_number"] = phone
        self.slots["slot_complaint_user_id"] = user_id

        logger.info("Completed wrapper: wrapper_customer_support_complaint_get_tickets.")