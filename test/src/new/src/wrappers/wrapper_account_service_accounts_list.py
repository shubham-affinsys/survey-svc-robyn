#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_account_service_accounts_list) to get User's Accounts Details...")

        slot_abort = "no"
        account_list_payload = []
        selected_account = ""
        status = "error"

        logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_USER_ACCOUNT_LIST) API...")
        try:
            response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_USER_ACCOUNT_LIST")
            slot_api_response = response.json()
            status_code = response.status_code
            logger.debug(f"API response is {slot_api_response}")

            logger.debug(f"Status Code: {status_code}")
            if status_code == 200:
                if slot_api_response.get("status") and slot_api_response.get("status")["errorCode"] == "000" and slot_api_response.get("data"):
                    accounts = slot_api_response.get("data")["accounts"]
                    for account in accounts:
                        payload = {
                            "title" : "XXXXXX" + str(account.get("accountId", ""))[-4:],
                            "type" : "payload",
                            "payload" : account.get("accountId", None),
                            "curreny_code" : account.get("acctCurrencyCode"),
                            "holder_name" : account.get("accountName")
                        }
                        account_list_payload.append(payload)
          
            if len(account_list_payload) == 1:
                status = "one"
                selected_account = account_list_payload[0]["title"]

            elif len(account_list_payload) > 1:
                status = "more"
          
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "API Fetched")
        except Exception as e:
            
            logger.error(f"Exception: {str(e)}")
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
            slot_abort = "yes"
    
        if status == "error":
            slot_abort = "yes"

        self.slots["slot_accounts_list_payload"] = account_list_payload
        self.slots["slot_account_list_status"] = status
        self.slots["slot_selected_account_number"] = selected_account
        logger.info(f"Completed {__name__} wrapper")