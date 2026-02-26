# wrapper
import json
import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class TicketCreation(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper_customer_support_complaint_create_ticket: Fetching complaint categories...")

        status = "error"
        assignee = "N/A"
        cat_name = "N/A"
        sub_cat_name = "N/A"
        ticket_details = {}
        ticket_id = None
        api_response = {}
        ticket_status = None
   
        try:
            logger.debug("Calling API_INT_CUSTOMER_SUPPORT_CREATE_TICKET...")
            response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_CREATE_TICKET")
            status_code = response.status_code

            logger.debug(f"API Response: {response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code in [200, 201]:
                api_response = {
                    "status": "success",
                    "data": json.loads(response.text),
                }
                ticket_details = api_response.get("data", {})

                if ticket_details:
                    status = "success"
                    ticket_id = ticket_details.get("srn")
                    cat_name = ticket_details.get("category_name").title()
                    sub_cat_name = ticket_details.get("subcategory_name").title()
                    ticket_status = ticket_details.get("status").upper()
                    assignee = (ticket_details.get("assignee_name", "")).replace("_", " ").title()
                    
                    if assignee == "":
                        assignee = "N/A"

        except Exception as e:
            logger.error(f"Exception occurred: {e}")
            status = "error"

        # Final slot_abort assignment based on status
        slot_abort = "no" if status == "success" else "yes"

        if ticket_details.get("srn"):
            status = "success"

        self.slots["slot_complaint_ticket_details"] = ticket_details
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_complaint_status"] = status
        self.slots["slot_complaint_ticket_id"] = ticket_id
        self.slots["slot_complaint_ticket_status"] = ticket_status
        self.slots["slot_complaint_assignee"] = assignee
        self.slots["slot_complaint_parent_category"] = cat_name
        self.slots["slot_complaint_sub_category"] = sub_cat_name


        logger.info("Completed wrapper: wrapper_customer_support_complaint_create_ticket.")