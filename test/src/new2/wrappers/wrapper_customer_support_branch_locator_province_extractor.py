#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_customer_support_branch_locator_province_extractor) to extract Provinces Locations...")

        slot_abort = "no"
        status = "error"

        location_payload = self.slots.get("slot_branch_location_payload", [])
        logger.debug(location_payload)
        selected_region = self.slots.get("slot_selected_branch_region", "")
        province_payload = []
        
        logger.debug(f"Trying to extract the Provices from the Location payload")
        if selected_region:
            try:
                seen_provinces = set()

                for location in location_payload:
                    if location["region"].strip().lower() == selected_region.strip().lower():

                        province = location["province"].strip()

                        if province not in seen_provinces:

                            seen_provinces.add(province)

                            province_payload.append({
                                "title": province.title(),
                                "type": "payload",
                                "payload": province.lower()
                            })

                province_payload.sort(key=lambda x: x["title"])

                status = "success"
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")
            
            except Exception as e:
                status = "error"
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
                slot_abort = "yes"
        
        if status == "error":
            slot_abort = "yes"

        self.slots["slot_branch_locator_province_payload"] = province_payload
        self.slots["slot_locator_status"] = status
        logger.info(f"Completed {__name__} wrapper")