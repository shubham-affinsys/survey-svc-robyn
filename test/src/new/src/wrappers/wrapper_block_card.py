import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_block_card) to block a card.")

        slot_abort = "no"
        status = "error"
        card_no = self.slots.get("slot_selected_user_card", "")
        block_reason = self.slots.get("slot_card_block_reason", "")
        otp = self.slots.get("slot_user_rmn_otp", "")

        try:
            logger.debug("Calling (API_EXT_BLOCK_CARD) API...")
            response = self.call_api(
                api_name="API_EXT_BLOCK_CARD",
                body={
                    "card_no": card_no,
                    "reason": block_reason,
                    "otp": otp
                }
            )

            resp_json = response.json()
            status_code = response.status_code
            logger.debug(f"API response: {resp_json}")
            logger.debug(f"Status code: {status_code}")

            if status_code == 200 and resp_json.get("status", {}).get("isSuccess"):
                masked_card = resp_json.get("data", {}).get("card_no", "")
                self.slots["slot_card_block_status"] = "success"
                self.slots["slot_blocked_card_no"] = masked_card
                self.slots["slot_card_block_message"] = f"Your card {masked_card} has been successfully blocked ✅\nFor a replacement, please visit your nearest branch or use internet banking."
                self.slots["slot_card_block_title"] = f"✅ Your Card is Now Blocked";
                status = "success"
            else:
                self.slots["slot_card_block_status"] = "failure"
                self.slots["slot_card_block_message"] = resp_json.get("status", {}).get("message", "Unable to block the card.")
                self.slots["slot_card_block_title"] = f"❌ Card Block Failed";

        except Exception as e:
            logger.error(f"Exception in blocking card: {e}")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"
            self.slots["slot_card_block_message"] = "An error occurred while blocking your card."

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_abort"] = slot_abort