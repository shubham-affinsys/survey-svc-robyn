#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_card_service_card_balance_picsum) to get Card Balance and generate its picsum")

    slot_abort = "no"
    card = self.slots.get("slot_selected_user_card")
    picsum_payload = {}
    picsum_link = ""
    status = "error"

    logger.debug(f"Calling (API_EXT_CARD_SERVICE_CARD_BALANCE) API...")
    try:
      response = self.call_api(api_name="API_EXT_CARD_SERVICE_CARD_BALANCE")
      slot_api_response = response.json()
      status_code = response.status_code
      logger.debug(f"API response is {slot_api_response}")
      logger.debug(f"Status Code: {status_code}")

      if status_code == 200:
        if slot_api_response.get("status") and slot_api_response["status"].get("errorCode") == "000" and slot_api_response.get("data"):
          picsum_payload = {
            "data": {
              "balance": str(slot_api_response["data"].get("outstandingBalance", 0.0)),
              "card_no": "XXXX XXXX " + card[-4:] if card else "",
              "card_curr": slot_api_response["data"].get("currencyCode", "")
            }
          }
          self.slots["slot_card_balance_picsum_data"] = picsum_payload

          selected_type = self.slots.get("slot_selected_card_type", "").lower()
          if "debit" in selected_type:
            card_type = "Debit Card"

          elif "credit" in selected_type:
            card_type = "Credit Card"

          else:
            card_type = "Card"
            
          self.slots["slot_selected_card_type"] = card_type


          self.slots["slot_card_no"] = picsum_payload["data"]["card_no"]
          self.slots["slot_card_curr"] = picsum_payload["data"]["card_curr"]
          self.slots["slot_card_balance"] = picsum_payload["data"]["balance"]

          logger.debug(f"Calling (API_EXT_CARD_SERVICE_CARD_BALANCE_PICSUM) API...")
          picsum_response = self.call_api(api_name="API_EXT_CARD_SERVICE_CARD_BALANCE_PICSUM")
          slot_picsum_api_response = picsum_response.json()
          picsum_status_code = picsum_response.status_code
          logger.debug(f"API response is {slot_picsum_api_response}")
          logger.debug(f"Status Code: {picsum_status_code}")

          if picsum_status_code == 200 and slot_picsum_api_response.get("result"):
            picsum_link = slot_picsum_api_response["result"]
            status = "success"

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"

    if status == "error":
      slot_abort = "yes"

    self.slots["slot_card_balance_picsum_link"] = picsum_link
    self.slots["slot_card_balance_picsum_status"] = status