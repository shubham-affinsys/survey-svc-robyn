from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_customer_support_branch_locator_branch_info_extractor) to extract details of a selected branch...")

        slot_abort = "no"
        status = "error"

        location_payload = self.slots.get("slot_branch_location_payload", [])
        selected_branch = self.slots.get("slot_selected_branch", "")

        logger.debug("Trying to match the selected branch in the location payload")

        branch_name = ""
        branch_address = ""
        branch_map_url = ""

        if selected_branch:
            try:
                for location in location_payload:
                    if location["branchName"].strip().lower() == selected_branch.strip().lower():
                        branch_name = location["branchName"].title()
                        branch_address = location["branchAddress"].title()
                        branch_map_url = location["locationUrl"]

                        status = "success"
                        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")
                        break  # Stop after finding the match

                if status != "success":
                    logger.warning("Selected branch not found in location payload")
                    self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "Branch Not Found")
                    slot_abort = "yes"

            except Exception as e:
                status = "error"
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
                slot_abort = "yes"

        else:
            logger.warning("No selected branch provided")
            slot_abort = "yes"

        self.slots["slot_branch_name"] = branch_name
        self.slots["slot_branch_address"] = branch_address
        self.slots["slot_branch_map_url"] = branch_map_url
        self.slots["slot_locator_status"] = status

        logger.info(f"Completed {__name__} wrapper")