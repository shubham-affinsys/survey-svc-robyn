import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class CreditCardCashoutWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("Starting CreditCardCashoutWrapper.")

        try:
            logger.info("Fetching user cards from API_EXT_CARD_SERVICE_USER_CARD_LIST.")
            # Fetch user cards from API
            response = self.call_api(api_name="API_EXT_CARD_SERVICE_USER_CARD_LIST")
            card_list_response = response.json()
            status_code = response.status_code

            logger.debug(f"Status Code: {status_code}")
            logger.info(f"------------------------------<Card list response>----------------------------------------\n\n {card_list_response}")

            accounts = card_list_response.get("data", {}).get("accounts", [])
            if not accounts:
                raise ValueError("No user cards found.")
            logger.info(f"Total user cards fetched: {len(accounts)}")

            # Fetch slot values
            selected_from_card_id = self.slots.get("slot_selected_credit_card")
            selected_to_card_id = self.slots.get("slot_selected_cashout_card")
            amount = self.slots.get("slot_credit_cashout_amount")
            tenure = self.slots.get("slot_credit_txn_tenure")

            logger.info(f"Selected 'from' card ID: {selected_from_card_id}")
            logger.info(f"Selected 'to' card ID: {selected_to_card_id}")
            logger.info(f"Transaction amount: {amount}, Tenure: {tenure}")

            # Select 'from' card and get cardName
            from_card = next((acc for acc in accounts if acc["cardId"] == selected_from_card_id), None)
            if not from_card:
                raise ValueError("Selected 'from' card not found in user cards.")
            from_card_name = from_card.get("cardName", "Card")
            masked_from_card = "XXXX-XXXX-XXXX-" + from_card["cardId"][-4:]
            logger.info(f"From card selected: {from_card_name}, Masked: {masked_from_card}")

            # Select 'to' card and mask
            to_card = next((acc for acc in accounts if acc["cardId"] == selected_to_card_id), None)
            masked_to_card = "XXXX-XXXX-XXXX-" + selected_to_card_id[-4:]
            logger.info(f"To card masked: {masked_to_card}")

            # Prepare message with emojis
            message = (
                f"💳 Card Name: {from_card_name}\n"
                f"💰 Transaction Amount: {amount}\n"
                f"⏳ Tenure: {tenure}\n"
                f"🏦 Cashout from: {masked_from_card}\n"
                f"📥 Cashout to: {masked_to_card}"
            )
            logger.info("Message prepared successfully.")

            # Store in slots
            self.slots["slot_credit_cashout_confirmation_title"] = "⚠️ Confirmation"
            self.slots["slot_credit_cashout_confirmation_message"] = message
            self.slots["slot_credit_cashout_from_masked"] = masked_from_card
            self.slots["slot_credit_cashout_from_name"] = from_card_name
            self.slots["slot_credit_cashout_to_masked"] = masked_to_card

            logger.info("Slots updated successfully with card details and message.")

            return {
                "title": self.slots["slot_credit_cashout_confirmation_title"],
                "message": self.slots["slot_credit_cashout_confirmation_message"]
            }

        except Exception as e:
            logger.error(f"Error in Credit Card Cashout wrapper: {e}")
            self.slots["slot_credit_cashout_confirmation_title"] = "Error ⚠️"
            self.slots["slot_credit_cashout_confirmation_message"] = "Unable to fetch card details."
            return {
                "title": self.slots["slot_credit_cashout_confirmation_title"],
                "message": self.slots["slot_credit_cashout_confirmation_message"]
            }