import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class CreditCardCashoutWrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper to call API_EXT_CREDIT_CARD_CASHOUT_POST for Credit Card Cashout.")

        try:
            # Gather slot data
            amount = self.slots.get("slot_credit_cashout_amount")
            tenure = self.slots.get("slot_credit_txn_tenure")
            cashout_from = self.slots.get("slot_credit_cashout_from_masked")
            cashout_to = self.slots.get("slot_credit_cashout_to_masked")
            cardName = self.slots.get("slot_credit_cashout_from_name")

            # Prepare API request body
            request_body = {
                "transactionAmount": amount,
                "tenureMonths": tenure,
                "cashoutFromCard": cashout_from,
                "cashoutToCard": cashout_to,
                "cardName": cardName
            }

            logger.info(f"API_EXT_CREDIT_CARD_CASHOUT_POST Request: {request_body}")

            # Actual API call
            api_response = self.call_api(
                api_name="API_EXT_CREDIT_CARD_CASHOUT_POST", 
                data={
                "transactionAmount": amount,
                "tenureMonths": tenure,
                "cashoutFromCard": cashout_from,
                "cashoutToCard": cashout_to,
                "cardName": cardName
            })

            response = api_response.json()


            logger.info(f"API_EXT_CREDIT_CARD_CASHOUT_POST Response: {response}")

            
            status = response.get("status", "failure")

            self.slots["slot_credit_cashout_status"] = status
            txnId = response.get("transactionId") if status == "success" else None
            self.slots["slot_credit_cashout_txnId"] = txnId

            logger.info(f"{status}, {txnId}")

            # Set title and message slots based on API status
            if status == "success":
                self.slots["slot_credit_cashout_title"] = "Cashout Successful ✅"
                self.slots["slot_credit_cashout_message"] = (
                    f"✅ Status: Your cash has been processed for this card.\n"
                    f"💳 Card Name: {cardName}\n"
                    f"💵 Transaction ID: {txnId}\n"
                    f"💰 Transaction Amount: {amount}\n"
                    f"⏳ Tenure: {tenure}\n"
                    f"🏦 Cashout From: {cashout_from}\n"
                    f"📥 Cashout To: {cashout_to}"
                )
            elif status == "failure":
                self.slots["slot_credit_cashout_title"] = "Cashout Failed ❌"
                self.slots["slot_credit_cashout_message"] = response.get("message", "Something went wrong.")

        except Exception as e:
            logger.error(f"Error in Credit Card Cashout wrapper: {e}")
            self.slots["slot_credit_cashout_status"] = "error"
            self.slots["slot_credit_cashout_txnId"] = None
            self.slots["slot_credit_cashout_title"] = "Error ⚠️"
            self.slots["slot_credit_cashout_message"] = "Unable to process cashout at this moment."

        return {
            "status": self.slots.get("slot_credit_cashout_status"),
            "transactionId": self.slots.get("slot_credit_cashout_txnId"),
            "title": self.slots.get("slot_credit_cashout_title"),
            "message": self.slots.get("slot_credit_cashout_message")
        }