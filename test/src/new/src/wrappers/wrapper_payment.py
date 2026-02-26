#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In (wrapper_account_service_account_balance) to check transfer eligibility")

        slot_abort = "no"
        account = self.slots.get("slot_selected_account_number")
        request_amount = float(self.slots.get("slot_amount", 0))
        payment_status = "fail"

        logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE) API...")
        try:
            response = self.call_api(api_name="API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE")
            slot_api_response = response.json()
            status_code = response.status_code
            logger.debug(f"API response is {slot_api_response}")
            logger.debug(f"Status Code: {status_code}")

            if status_code == 200:
                if slot_api_response.get("status") and slot_api_response.get("status")["errorCode"] == "000" and slot_api_response.get("data"):
                    available_balance = float(slot_api_response["data"].get("availableBalance", 0.0))
                    account_currency = slot_api_response["data"].get("acctCurrencyCode", "")

                    self.slots["slot_payee_account_number_masked"] = ("XXX XXXX " + account[-4:]) if account else "N/A"
                    self.slots["slot_payee_account_currency"] = account_currency

                    if request_amount <= available_balance:
                        payment_status = "success"
                    else:
                        payment_status = "low balance"
                else:
                    payment_status = "fail"
            else:
                payment_status = "fail"

        except Exception as e:
            logger.error(f"Exception: {str(e)}")
            self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
            slot_abort = "yes"
            payment_status = "fail"

        self.slots["slot_payment_status"] = payment_status

        if payment_status == "fail":
            slot_abort = "yes"