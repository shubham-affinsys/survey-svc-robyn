import json
import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_activate_card) to simulate card activation via API")

        card = self.slots.get("slot_selected_user_card") 
        otp = self.slots.get("slot_user_rmn_otp")             
        customer_id = self.slots.get("slot_user_rmn")  

        status = "error"
        message = "❌ Unable to activate card. Please contact customer support."

        set_card_pin_payload = []

        try:
            request_body = {
                "card_no": card,
                "customer_id": customer_id,
                "otp": otp
            }

            logger.debug(f"Calling API_EXT_CARD_ACTIVATE with body: {request_body}")

            response = self.call_api(
                api_name="API_EXT_CARD_ACTIVATE",
                body=request_body
            )

            result = response.json()
            status_code = response.status_code
            logger.debug(f"API response: {result}, status_code: {status_code}")

            if status_code == 200 and result.get("status") == "success":
                status = "success"
                title = f"Card Activated Successfully ✅"
                message = f"🎉 Congratulations!\n✅ Card ending in {card[-4:]} has been successfully activated."

                set_card_pin_payload = [
                    {
                        "title": "🔢 Set Card PIN",
                        "type": "payload",
                        "payload": "set card pin"
                    },
                    {
                        "title": "↩️ Back",
                        "type": "payload",
                        "payload": "card services"
                    },
                    {
                        "title": "🏠 Main Menu",
                        "type": "payload",
                        "payload": "main menu"
                    }  
                ]
                
                

            else :
                status = "failure"
                title = f"❌ Card Activation Failed"
                message = result.get("message", message)

                set_card_pin_payload = [
                    {
                        "title": "↩️ Back",
                        "type": "payload",
                        "payload": "card services"
                    },
                    {
                        "title": "🏠 Main Menu",
                        "type": "payload",
                        "payload": "main menu"
                    }  
                ]

        except Exception as e:
            logger.error(f"Card activation failed: {str(e)}")
            message = "❌ Something went wrong. Please try again later."

        self.slots["slot_card_activation_status"] = status
        self.slots["slot_card_activation_message"] = message
        self.slots["slot_card_activation_title"] = title
        self.slots["slot_set_card_pin_payload"] = set_card_pin_payload
        self.slots["slot_abort"] = "no" if status == "success" else "yes"