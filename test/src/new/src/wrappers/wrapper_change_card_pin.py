import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):

    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_change_pin) to call API_EXT_CHANGE_CARD_PIN.")

        slot_card_no = self.slots.get("slot_selected_user_card", "")
        slot_existing_pin = self.slots.get("slot_existing_card_pin", "")
        slot_new_pin = self.slots.get("slot_new_card_pin", "")

        # Default values
        response_data = {
            "status": "error",
            "message": "Unable to process request"
        }
        change_status = "error" 

        try:


            slot_api_response = self.call_api(
                api_name="API_EXT_CHANGE_CARD_PIN", 
                body={
                "card_number": slot_card_no,
                "existing_pin": slot_existing_pin,
                "new_pin": slot_new_pin,
                "customer_id": "789123456",
                "channel": "WEBCHAT"
            })
            logger.debug(f"API Response (change card pin): {slot_api_response}")
            response_data = slot_api_response.json()
            status_code = getattr(slot_api_response, "status_code", 200)  # fallback to 200 if attribute missing
            logger.debug(f"API response: {response_data}")
            logger.debug(f"Status code: {status_code}")

            if status_code == 200 and response_data.get("status") == "success":
                change_status = "success"
            else:
                change_status = "failure"

        except Exception as e:
            logger.error(f"Error calling API_EXT_CHANGE_CARD_PIN: {e}")
            response_data = {
                "status": "error",
                "message": "Technical error occurred while changing PIN.",
                "error_code": "TECH_ERROR"
            }
            change_status = "error"

        self.slots["slot_change_card_pin_status"] = change_status