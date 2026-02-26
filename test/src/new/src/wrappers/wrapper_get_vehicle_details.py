#wrapper
from core.utils import wrappers
import logging
from datetime import date

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_get_vehicle_details) fetching the vehicle data....")

    slot_abort = "no"
    slot_vehicle_type = ""

    logger.debug("Calling (API_EXT_get_vehicle_details) API....")
    api_reponse = self.call_api(api_name="API_EXT_GET_VEHICLE_DETAILS")
    response = api_reponse.json()
    logger.debug(f"API Response: {response}")

    status = response["status"]
    logger.debug(f"API Status: {status}")

    if status == "success":
        logger.debug(f"API Status: {status} successfull")
        slot_vehicle_type = response["vehicle"].get("vehicleType")
    else:
        slot_abort = "yes"
        slot_vehicle_type = "null"
    

    today = date.today()
    slot_today = today.strftime("%d/%m/%Y")

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_today"] = slot_today
    self.slots["slot_vehicle_type"] = slot_vehicle_type