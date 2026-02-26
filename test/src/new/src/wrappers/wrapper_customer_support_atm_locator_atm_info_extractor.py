from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_customer_support_atm_locator_atm_info_extractor) to extract details of a selected atm...")

        slot_abort = "no"
        status = "error"

        location_payload = self.slots.get("slot_atm_location_payload", [])
        selected_atm = self.slots.get("slot_selected_atm", "")

        logger.debug("Trying to match the selected atm in the location payload")

        atm_name = ""
        atm_address = ""
        atm_map_url = ""

        if selected_atm:
            try:
                for location in location_payload:
                    if location["atmName"].strip().lower() == selected_atm.strip().lower():
                        atm_name = location["atmName"].title()
                        atm_address = location["atmAddress"].title()
                        atm_map_url = location["locationUrl"]

                        status = "success"
                        self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")
                        break  # Stop after finding the match

                if status != "success":
                    logger.warning("Selected atm not found in location payload")
                    self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "atm Not Found")
                    slot_abort = "yes"

            except Exception as e:
                status = "error"
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
                slot_abort = "yes"

        else:
            logger.warning("No selected atm provided")
            slot_abort = "yes"

        self.slots["slot_atm_name"] = atm_name
        self.slots["slot_atm_address"] = atm_address
        self.slots["slot_atm_map_url"] = atm_map_url
        self.slots["slot_locator_status"] = status

        logger.info(f"Completed {__name__} wrapper")