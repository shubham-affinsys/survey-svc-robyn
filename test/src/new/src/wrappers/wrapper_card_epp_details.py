import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper to fetch selected credit transaction details.")

        try:
            # Get the payload list and selected transaction key from slots
            payload_list = self.slots.get("slot_payload_list", {})
            selected_key = self.slots.get("slot_selected_credit_txn", "")

            logger.info(f"Selected Transaction Key: {selected_key}")
            logger.info(f"Payload List: {payload_list}")

            # Find the transaction details
            txn_details = payload_list.get(selected_key, None)

            if txn_details:
                # Save values in separate slots
                amount = txn_details.get("amount", 0)
                if amount is not None:
                    try:
                        self.slots["slot_epp_amount"] = float(f"{float(amount):.2f}")
                    except (ValueError, TypeError):
                        self.slots["slot_epp_amount"] = None
                    
                else:
                    self.slots["slot_epp_amount"] = None

                #self.slots["slot_epp_amount"] = txn_details.get("amount")
                self.slots["slot_epp_currency"] = txn_details.get("currency")
                self.slots["slot_epp_description"] = txn_details.get("description")
                self.slots["slot_epp_accountEnding"] = txn_details.get("accountEnding")
                self.slots["slot_epp_date"] = txn_details.get("date")

                logger.info("Transaction details stored in respective slots successfully.")
                status = "success"
            else:
                logger.warning("No transaction found for the given key.")
                status = "not_found"

        except Exception as e:
            logger.error(f"Error while processing transaction details: {e}")
            status = "error"

        return {
            "status": status,
            "selected_transaction": selected_key
        }