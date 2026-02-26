import json
import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_card_service_card_statement_picsum) to get Card Statement and generate its picsum")

        slot_abort = "no"
        card = self.slots.get("slot_selected_user_card")

        picsum_link = ""
        status = "error"

        logger.debug("Calling (API_EXT_GET_CARD_STATEMENT) API...")
        try:
            response = self.call_api(api_name="API_EXT_GET_CARD_STATEMENT")
            slot_api_response = response.json()
            status_code = response.status_code
            logger.debug(f"API response is {slot_api_response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code == 200 and slot_api_response.get("status", {}).get("errorCode") == "000" and slot_api_response.get("data"):
                data = slot_api_response["data"]

                # Build the correct payload
                picsum_payload = {
                    "card_no": data.get("cardNumber", ""),
                    "card_type": data.get("cardType", ""),
                    "currency": data.get("currencyCode", ""),
                    "opening_balance": str(data.get("openingBalance", 0.0)),
                    "closing_balance": str(data.get("closingBalance", 0.0)),
                    "total_debit": str(data.get("totalDebit", 0.0)),
                    "total_credit": str(data.get("totalCredit", 0.0)),
                    "statement_period": {
                        "from": data.get("statementPeriod", {}).get("from", ""),
                        "to": data.get("statementPeriod", {}).get("to", "")
                    },
                    "transactions": [
                        {
                            "transactionDate": txn.get("transactionDate", ""),
                            "valueDate": txn.get("valueDate", ""),
                            "amount": str(txn.get("amount", "")),
                            "currency": txn.get("currency", ""),
                            "transactionType": txn.get("transactionType", ""),
                            "runningBalance": str(txn.get("runningBalance", "")),
                            "remarks": txn.get("remarks", "")
                        }
                        for txn in data.get("transactionList", [])
                    ]
                }

                # Optional slots
                self.slots["slot_card_statement_picsum_data"] = picsum_payload
                self.slots["slot_card_no"] = picsum_payload["card_no"]
                self.slots["slot_card_type"] = picsum_payload["card_type"]
                self.slots["slot_card_statement_opening_balance"] = picsum_payload["opening_balance"]
                self.slots["slot_card_statement_closing_balance"] = picsum_payload["closing_balance"]

                logger.debug("Calling (API_EXT_CARD_STATEMENT_PICSUM) API for generating image...")

                picsum_response = self.call_api(
                    api_name="API_EXT_CARD_STATEMENT_PICSUM",
                    body={
                        "template": "card_statement_picsum",
                        "data": json.dumps(picsum_payload)  # Correct: NO extra "data" nesting
                    }
                )

                slot_picsum_api_response = picsum_response.json()
                picsum_status_code = picsum_response.status_code
                logger.debug(f"PICSUM API response is {slot_picsum_api_response}")
                logger.debug(f"PICSUM Status Code: {picsum_status_code}")

                if picsum_status_code == 200 and slot_picsum_api_response.get("result"):
                    picsum_link = slot_picsum_api_response["result"]
                    status = "success"

        except Exception as e:
            logger.error(f"Exception: {str(e)}")
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
            slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_card_statement_picsum_link"] = picsum_link
        self.slots["slot_card_statement_picsum_status"] = status
        self.slots["slot_abort"] = slot_abort