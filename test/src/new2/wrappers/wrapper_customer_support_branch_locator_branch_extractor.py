from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_customer_support_branch_locator_branch_extractor) to extract Branches in a Province...")

        slot_abort = "no"
        status = "error"

        location_payload = self.slots.get("slot_branch_location_payload", [])
        logger.debug(location_payload)
        selected_province = self.slots.get("slot_selected_branch_province", "")
        branches_payload = []

        logger.debug("Trying to extract the Branches from the Location payload")
        if selected_province:
            try:
                for location in location_payload:
                    if location["province"].strip().lower() == selected_province.strip().lower():
                        branches_payload.append({
                            "title": location["branchName"].title(),
                            "type": "payload",
                            "payload": location["branchName"].lower()
                        })

                branches_payload.sort(key=lambda x: x["title"])

                status = "success"
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")

            except Exception as e:
                status = "error"
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
                slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_branch_locator_branch_payload"] = branches_payload
        self.slots["slot_locator_status"] = status
        logger.info(f"Completed {__name__} wrapper")