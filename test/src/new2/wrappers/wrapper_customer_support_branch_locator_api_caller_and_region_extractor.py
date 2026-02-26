# wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper_customer_support_branch_locator_api_caller_and_region_extractor: Fetching bank locations...")

        slot_abort = "no"
        status = "error"
        location_payload = []
        regions_payload = []

        try:
            logger.debug("Calling API_EXT_CUSTOMER_SUPPORT_BRANCH_LOCATOR...")
            response = self.call_api(api_name="API_EXT_CUSTOMER_SUPPORT_BRANCH_LOCATOR")
            status_code = response.status_code
            api_response = response.json()

            logger.debug(f"API response: {api_response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code == 200 and api_response.get("status", {}).get("errorCode") == "000":
                location_payload = api_response.get("data", [])

                seen_regions = set()

                for item in location_payload:
                    region = item.get("region", "").strip()
                    if region and region.lower() not in seen_regions:
                        seen_regions.add(region.lower())
                        regions_payload.append({
                            "title": region.title(),
                            "type": "payload",
                            "payload": region.lower()
                        })
                
                regions_payload.sort(key=lambda x: x["title"])
                status = "success"
                self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")
            else:
                raise ValueError("Invalid API response or error code.")

        except Exception as e:
            logger.error(f"Exception occurred: {e}")
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
            slot_abort = "yes"
            status = "error"

        self.slots["slot_branch_locator_region_payload"] = regions_payload
        self.slots["slot_locator_status"] = status
        self.slots["slot_branch_location_payload"] = location_payload

        logger.info("Completed wrapper: wrapper_customer_support_branch_locator_api_caller_and_region_extractor.")