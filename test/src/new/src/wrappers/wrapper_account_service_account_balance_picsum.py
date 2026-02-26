#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_account_service_account_balance_picsum) to get Account Balance and genrate it's picsum")

    slot_abort = "no"
    account = self.slots.get("slot_selected_account_number")
    picsum_payload = {}
    picsum_link = ""
    status = "error"

    logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE) API...")
    try:
      response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE")
      slot_api_response = response.json()
      status_code = response.status_code
      logger.debug(f"API response is {slot_api_response}")

      logger.debug(f"Status Code: {status_code}")
      if status_code == 200:
        if slot_api_response.get("status") and slot_api_response.get("status")["errorCode"] == "000" and slot_api_response.get("data"):
            picsum_payload = {
                              "data": {
                                  "balance": slot_api_response.get("data")["availableBalance"],
                                  "account_no": ("XXX XXXX " + account[-4:]),
                                  "account_curr": slot_api_response.get("data")["acctCurrencyCode"]
                            }
           }
            self.slots["slot_account_balance_picsum_data"] = picsum_payload

            logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE_PICSUM) API...")
            picsum_response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE_PICSUM")
            slot_picsum_api_response = picsum_response.json()
            picsum_status_code = picsum_response.status_code
            logger.debug(f"API response is {slot_picsum_api_response}")

            logger.debug(f"Status Code: {picsum_status_code}")
            if picsum_status_code == 200:
                if slot_picsum_api_response.get("result"):
                    picsum_link = slot_picsum_api_response.get("result")
                    status = "success"

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"
    
    if status == "error":
      slot_abort = "yes"

    self.slots["slot_account_balance_picsum_link"] = picsum_link
    self.slots["slot_account_balance_picsum_status"] = status