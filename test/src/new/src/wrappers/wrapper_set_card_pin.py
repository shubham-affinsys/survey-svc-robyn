import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_set_pin) to set a card PIN.")

        slot_abort = "no"
        status = "error"

        card_no = self.slots.get("slot_selected_user_card", "")
        card_pin = self.slots.get("slot_card_pin", "")

        try:
            logger.debug("Calling (API_EXT_SET_CARD_PIN) API...")
            response = self.call_api(
                api_name="API_EXT_SET_CARD_PIN",  # Demo bypass API
                body={
                    "card_no": card_no,
                    "new_pin": card_pin,
                    "channel": "WEBCHAT"
                }
            )

            resp_json = response.json()
            status_code = getattr(response, "status_code", 200)  # fallback to 200 if attribute missing
            logger.debug(f"API response: {resp_json}")
            logger.debug(f"Status code: {status_code}")

            if status_code == 200 and resp_json.get("status") == "success":
                masked_card = resp_json.get("data", {}).get("card_number", "")
                self.slots["slot_card_pin_status"] = "success"
                self.slots["slot_card_pin_message"] = f"Your card PIN for {masked_card} has been set successfully ✅"
                status = "success"
            else:
                self.slots["slot_card_pin_status"] = "failure"
                self.slots["slot_card_pin_message"] = resp_json.get("message", "Unable to set the card PIN.")

        except Exception as e:
            logger.error(f"Exception in setting card PIN: {e}", exc_info=True)
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"
            self.slots["slot_card_pin_message"] = "An error occurred while setting your card PIN."

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_abort"] = slot_abort