#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("in (wrapper_get_insurer_list) fetching the data of insurers......")

    slot_abort = "no"
    slot_insurer_list = []

    logger.debug("Calling (API_EXT_get_insurer_list) API...")
    api_response = self.call_api(api_name="API_EXT_GET_INSURER_LIST")
    response = api_response.json()
    logger.debug(f"API Response: {response}")

    status = response.get("status")
    logger.debug(f"API Status: {status}")

    if status == "success":
        insurers = response["insurers"]
        slot_insurer_list = [{
            "title": insurer["name"],
            "type": "payload",
            "payload": insurer["name"]
        } for insurer in insurers]
    else:
        slot_abort = "yes"
        slot_insurer_list = slot_insurer_list.append("null")


    self.slots["slot_abort"] = slot_abort
    self.slots["slot_insurer_list"] = slot_insurer_list