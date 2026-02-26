# wrapper_card_service_with_balance.py
from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class WrapperCardServiceWithBalance(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (WrapperCardServiceWithBalance) to get User's Card Details with Balance...")

        slot_abort = "no"
        card_list_payload = []
        status = "error"

        try:
            # Step 1: Get user's card list
            logger.debug("Calling (API_EXT_CARD_SERVICE_USER_CARD_LIST) API...")
            resp_card_list = self.call_api(api_name="API_EXT_CARD_SERVICE_USER_CARD_LIST")
            card_list_json = resp_card_list.json()
            logger.debug(f"User Card List API Response: {card_list_json}")

            if resp_card_list.status_code == 200 \
               and card_list_json.get("status", {}).get("errorCode") == "000" \
               and "data" in card_list_json:

                accounts = card_list_json["data"].get("accounts", [])
                logger.debug(f"Total cards found: {len(accounts)}")

                # Step 2: For each card, get balance info
                for card in accounts:
                    card_id = card.get("cardId")
                    if not card_id:
                        continue

                    ledger_balance = "N/A"
                    try:
                        logger.debug(f"Calling (API_EXT_CARD_SERVICE_CARD_BALANCE) for card {card_id}...")
                        resp_balance = self.call_api(
                            api_name="API_EXT_CARD_SERVICE_CARD_BALANCE",
                            body={"cardId": card_id}  # adjust if API takes query params
                        )
                        balance_json = resp_balance.json()
                        logger.debug(f"Card Balance API Response for {card_id}: {balance_json}")

                        if resp_balance.status_code == 200 \
                           and balance_json.get("status", {}).get("errorCode") == "000" \
                           and balance_json.get("data"):
                            ledger_balance = balance_json["data"].get("ledgerBalance", "N/A")

                    except Exception as e:
                        logger.error(f"Failed to fetch balance for card {card_id}: {str(e)}")

                    # Build final payload
                    payload = {
                        "title": f"XXXXXX{str(card_id)[-4:]} - Balance: {ledger_balance}",
                        "type": "payload",
                        "payload": card_id
                    }
                    card_list_payload.append(payload)

                status = "pass"
                self.slots["slot_final_log_to_producer"] = self.log_stage(
                    "Final Response", "Goal Completed", "API Fetched"
                )

            else:
                logger.error("Card list API did not return success.")
                slot_abort = "yes"

        except Exception as e:
            logger.error(f"Exception in WrapperCardServiceWithBalance: {str(e)}")
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "Goal Not Completed", "API Failed"
            )
            slot_abort = "yes"

        if status == "error":
            slot_abort = "yes"

        self.slots["slot_cards_list_payload"] = card_list_payload
        self.slots["slot_card_list_status"] = status
        self.slots["slot_abort"] = slot_abort

        logger.info("WrapperCardServiceWithBalance executed completely.")