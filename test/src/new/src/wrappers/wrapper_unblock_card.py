import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_unblock_card) to unblock a card.")

        slot_abort = "no"
        status = "error"
        card_no = self.slots.get("slot_selected_user_card", "")
        unblock_reason = self.slots.get("slot_card_unblock_reason", "")
        otp = self.slots.get("slot_user_rmn_otp", "")

        try:
            logger.debug("Calling (API_EXT_UNBLOCK_CARD) API...")
            response = self.call_api(
                api_name="API_EXT_UNBLOCK_CARD",  # Demo bypass API
                body={
                    "card_no": card_no,
                    "reason": unblock_reason,
                    "otp": otp
                }
            )

            resp_json = response.json()
            status_code = response.status_code
            logger.debug(f"API response: {resp_json}")
            logger.debug(f"Status code: {status_code}")

            if status_code == 200 and resp_json.get("status", {}).get("isSuccess"):
                masked_card = resp_json.get("data", {}).get("card_no", "")
                self.slots["slot_card_unblock_status"] = "success"
                self.slots["slot_unblocked_card_no"] = masked_card[:-4]
                self.slots["slot_card_unblock_title"] = "🔓 Card Unblocked Successfully"
                self.slots["slot_card_unblock_message"] = f"Your card XXXX-XXXX-XXXX-{masked_card} has been successfully unblocked ✅"
                status = "success"
            else:
                self.slots["slot_card_unblock_status"] = "failed"
                self.slots["slot_card_unblock_title"] = "❌ Card Unblock Failed"
                self.slots["slot_card_unblock_message"] = resp_json.get("status", {}).get("message", "Unable to unblock the card.")

        except Exception as e:
            logger.error(f"Exception in unblocking card: {e}")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_abort"] = slot_abort