#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_list) to get User's Card Details...")

        slot_abort = "no"
        card_list_payload = []
        selected_card = ""
        status = "error"

        payee_card = self.slots.get("slot_selected_user_card", None)
        transfer_to_card_type = self.slots.get("slot_transfer_to_card_type", None)
        transfer_from_card_type = self.slots.get("slot_transfer_from_card_type", None)

        if transfer_from_card_type is None:
            transfer_from_card_type = transfer_to_card_type

        logger.debug(f"Calling (API_EXT_CARD_SERVICE_USER_CARD_LIST) API...")
        try:
            response = self.call_api(api_name="API_EXT_CARD_SERVICE_USER_CARD_LIST")
            slot_api_response = response.json()
            status_code = response.status_code
            logger.debug(f"API response is {slot_api_response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code == 200:
                if (
                    slot_api_response.get("status")
                    and slot_api_response["status"].get("errorCode") == "000"
                    and slot_api_response.get("data")
                ):
                    cards = slot_api_response["data"].get("accounts", [])

                    for card in cards:
                        card_id = card.get("cardId")
                        card_type = card.get("cardType")  
                        
                        if self.slots.get("slot_transfer_from_card_type") is None:
                            add_card = True
                        else:
                            if (
                                card_id == payee_card
                                and transfer_from_card_type == transfer_to_card_type
                            ):
                                add_card = False
                            else:
                                add_card = True

                        if add_card:
                            payload = {
                                "title": "XXXXXX" + str(card_id or "")[-4:],
                                "type": "payload",
                                "payload": card_id,
                            }
                            card_list_payload.append(payload)

            status = "pass"
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Completed", "API Fetched"
            )
        except Exception as e:
            logger.error(f"Exception: {str(e)}")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_cards_list_payload"] = card_list_payload
        self.slots["slot_card_list_status"] = status
        self.slots["slot_selected_card_number"] = selected_card
        logger.info(f"wrapper working completely fine")