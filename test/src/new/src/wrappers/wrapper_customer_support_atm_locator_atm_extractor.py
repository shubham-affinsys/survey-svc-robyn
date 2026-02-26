from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_customer_support_atm_locator_atm_extractor) to extract atm in a Province...")

        slot_abort = "no"
        status = "error"

        location_payload = self.slots.get("slot_atm_location_payload", [])
        logger.debug(location_payload)
        selected_province = self.slots.get("slot_selected_atm_province", "")
        atm_payload = []

        logger.debug("Trying to extract the atm from the Location payload")
        if selected_province:
            try:
                for location in location_payload:
                    if location["province"].strip().lower() == selected_province.strip().lower():
                        atm_payload.append({
                            "title": location["atmName"].title(),
                            "type": "payload",
                            "payload": location["atmName"].lower()
                        })

                atm_payload.sort(key=lambda x: x["title"])

                status = "success"
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")

            except Exception as e:
                status = "error"
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
                slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_atm_locator_atm_payload"] = atm_payload
        self.slots["slot_locator_status"] = status
        logger.info(f"Completed {__name__} wrapper")