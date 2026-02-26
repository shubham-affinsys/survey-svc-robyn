#wrapper
from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_payment_account_list) to get User's Accounts Details...")

        slot_abort = "no"
        account_list_payload = []
        selected_account = ""
        status = "error"
        transfer_to = self.slots.get("slot_transfer_to_account_number", None)

        if self.slots.get("slot_all_accounts_payload", None) is None:
            logger.debug("Fetching accounts from API (first run)...")
            try:
                response = self.call_api(api_name="API_EXT_ACCOUNT_SERVICE_USER_ACCOUNT_LIST")
                slot_api_response = response.json()
                status_code = response.status_code
                logger.debug(f"API response is {slot_api_response}")
                logger.debug(f"Status Code: {status_code}")

                if (
                    status_code == 200
                    and slot_api_response.get("status")
                    and slot_api_response["status"].get("errorCode") == "000"
                    and slot_api_response.get("data")
                ):
                    accounts = slot_api_response["data"].get("accounts", [])
                    for account in accounts:
                        payload = {
                            "title": "XXXXXX" + str(account.get("accountId", ""))[-4:],
                            "type": "payload",
                            "payload": account.get("accountId"),
                            "curreny_code": account.get("acctCurrencyCode"),
                            "holder_name": account.get("accountName"),
                        }
                        account_list_payload.append(payload)

                self.slots["slot_all_accounts_payload"] = account_list_payload

                self.slots["slot_final_log_to_producer"] = self.log_stage(
                    "Final Response", "Goal Completed", "API Fetched"
                )

            except Exception as e:
                logger.error(f"Exception: {str(e)}")
                self.slots["slot_final_log_to_producer"] = self.log_stage(
                    "Final Response", "Goal Not Completed", "API Failed"
                )
                slot_abort = "yes"

        else:
            logger.debug("Using cached accounts (second run)...")
            all_accounts = self.slots.get("slot_all_accounts_payload", [])
            for acc in all_accounts:
                if acc["payload"] != transfer_to:
                    account_list_payload.append(acc)

        if len(account_list_payload) == 1:
            status = "one"
            selected_account = account_list_payload[0]["title"]
        elif len(account_list_payload) > 1:
            status = "more"
        elif not account_list_payload:
            status = "error"
            slot_abort = "yes"

        self.slots["slot_accounts_list_payload"] = account_list_payload
        self.slots["slot_account_list_status"] = status
        self.slots["slot_selected_account_number"] = selected_account

        logger.info(f"Completed {__name__} wrapper")