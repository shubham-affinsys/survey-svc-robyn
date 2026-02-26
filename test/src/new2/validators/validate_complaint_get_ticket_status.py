from core.utils import validators
import logging

MAX_RETRIES_LIMIT = 3

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class TicketSelection(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_input = str(self.value).lower()
        selected_ticket = None

        slot_ticket_payload = self.slots.get("slot_complaint_ticket_payload", [])
        slot_ticket_details = self.slots.get("slot_complaint_ticket_details", [])

        logger.debug(f"[TicketSelection] User input: {user_input}")
        logger.debug(f"[TicketSelection] Available tickets: {slot_ticket_payload}")

        if user_input in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            logger.info("[TicketSelection] User aborted ticket selection")
            self.slots["slot_complaint_ticket_payload"] = None
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "User Aborted", "User Cancelled"
            )
            await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

        else:
            for index, quickreply in enumerate(slot_ticket_payload):
                if user_input == quickreply.get("payload", "").lower():
                    selected_ticket = slot_ticket_details[index]
                    break

            if selected_ticket:
                self.slots["slot_complaint_selected_ticket_id"] = str(selected_ticket.get("id", "N/A"))
                self.slots["slot_complaint_selected_ticket"] = selected_ticket
                self.slots["slot_complaint_ticket_status"] = selected_ticket.get("status", "N/A")
                self.slots["slot_complaint_ticket_category"] = selected_ticket.get("category_name", "N/A")
                self.slots["slot_complaint_ticket_subcategory"] = selected_ticket.get("subcategory_name", "N/A")
                self.slots["slot_complaint_ticket_assignee"] = (selected_ticket.get("assignee_name", ""))

                if self.slots.get("slot_complaint_ticket_assignee") in ["", None]:
                    self.slots["slot_complaint_ticket_assignee"] = "N/A"
                else:
                    self.slots["slot_complaint_ticket_assignee"] = (self.slots.get("slot_complaint_ticket_assignee")).replace("_", " ").title()

                    
                self.slots["slot_complaint_ticket_priority"] = selected_ticket.get("priority", "N/A")
                self.slots["slot_complaint_ticket_subject"] = selected_ticket.get("summary", "N/A")
                self.slots["slot_complaint_ticket_description"] = selected_ticket.get("description", "N/A")
                

                logger.info(
                    f"[TicketSelection] Selected ticket ID: {selected_ticket.get('id')}, "
                    f"Status: {selected_ticket.get('status')}"
                )

                if "ESCALATION" in self.slots["slot_complaint_ticket_status"]:
                    if selected_ticket.get("assignee_name"):
                        self.slots["slot_complaint_ticket_status"] = "IN_PROCESS"
                    else:
                        self.slots["slot_complaint_ticket_status"] = "UNSOLVED"

                self.slots["slot_complaint_ticket_srn"] = selected_ticket.get("srn", "N/A")

            else:
                logger.warning("[TicketSelection] No matching ticket found")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_complaint_invalid_ticket",
                    max_retries_reached_utter="utter_max_retries",
                )