from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class WrapperGetCreditTransactions(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In WrapperGetCreditTransactions to fetch user's credit transactions...")

        slot_abort = "no"
        transactions_payload = []
        payload_dict = {}  # ✅ dictionary keyed by credit_txn_id
        status = "error"

        request_payload = {
            "userId": self.slots.get("slot_user_id", "12345"),
            "accountNumber": self.slots.get("slot_account_number", "XX-8973")
        }

        try:
            logger.debug(f"Calling API_EXT_GET_CREDIT_TRANSACTIONS with: {request_payload}")
            response = self.call_api(
                api_name="API_EXT_GET_CREDIT_TRANSACTIONS",
                payload=request_payload
            )
            status_code = response.status_code

            try:
                slot_api_response = response.json()
            except Exception:
                logger.error("API did not return valid JSON")
                slot_api_response = {}

            logger.debug(f"API response JSON: {slot_api_response} (status: {status_code})")

            if status_code == 200:
                if (
                    slot_api_response.get("status") and
                    slot_api_response["status"].get("errorCode") == "000" and
                    slot_api_response.get("data")
                ):
                    transactions = slot_api_response["data"].get("transactions", [])

                    for txn in transactions:
                        txn_id = txn.get("credit_txn_id")
                        if not txn_id:
                            logger.warning(f"Skipping transaction with missing credit_txn_id: {txn}")
                            continue

                        # Build display title
                        desc = txn.get("description", "").strip()
                        last4 = str(txn.get("accountEnding", ""))[-4:]
                        title = f"{desc} • ending {last4}"

                        # Add payload for button list in bot
                        transactions_payload.append({
                            "title": title,
                            "type": "payload",
                            "payload": txn_id
                        })

                        # ✅ Store details in dict keyed by txn_id
                        payload_dict[txn_id] = {
                            "amount": txn.get("amount"),
                            "currency": txn.get("currency"),
                            "description": txn.get("description", ""),
                            "accountEnding": txn.get("accountEnding", ""),
                            "date": txn.get("date", "")
                        }

                    status = "pass"
                    self.slots["slot_final_log_to_producer"] = self.log_stage(
                        "Final Response", "Goal Completed", "API Fetched"
                    )
                else:
                    logger.warning("API success flag missing or no data present")
            else:
                logger.error(f"API returned non-200 status code: {status_code}")

        except Exception as e:
            logger.exception(f"Exception in WrapperGetCreditTransactions: {e}")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        # ✅ Store final slots
        self.slots["slot_transactions_list_payload"] = transactions_payload
        self.slots["slot_payload_list"] = payload_dict  # <-- now a dict, not a list
        self.slots["slot_transactions_list_status"] = status
        self.slots["slot_abort"] = slot_abort

        # Debug logging for slot contents
        logger.debug(f"slot_transactions_list_payload: {transactions_payload}")
        logger.debug(f"slot_payload_list: {payload_dict}")
        logger.debug(f"slot_transactions_list_status: {status}")
        logger.debug(f"slot_abort: {slot_abort}")

        logger.info("WrapperGetCreditTransactions finished processing.")