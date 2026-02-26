#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_account_service_mini_statement_picsum) to get Mini Statment and genrate it's picsum")

    slot_abort = "no"
    account = self.slots.get("slot_selected_account_number")

    picsum_payload = {
        "account_no" : "",
        "curr_code" : ""
    }

    picsum_link = ""
    status = "error"

    logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_MINI_STATEMENT) API...")
    try:
        response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_MINI_STATEMENT")
        slot_api_response = response.json()
        status_code = response.status_code
        logger.debug(f"API response is {slot_api_response}")

        logger.debug(f"Status Code: {status_code}")
        if status_code == 200:
            if slot_api_response.get("status") and slot_api_response.get("status")["errorCode"] == "000" and slot_api_response.get("data"):
                picsum_payload["account_no"] =  ("XXX XXXX " + account[-4:])
                picsum_payload["curr_code"] = slot_api_response.get("data")["acctCurrencyCode"]

                transactions = slot_api_response.get("data")["transactionSummary"]
                data = []
                for txn in transactions:
                    data_payload = {
                        "ref" : (str(txn.get("transactionRemarks", "Unknown")).split("REV:"))[1][:25],
                        "date" : (str(txn.get("transactionDate", "yyyy-mm-dd")).split("T"))[0],
                        "type" : str(txn.get("transactionType", "XXXXX")),
                        "amount" : str(txn.get("transactionAmount", "0.00")) 
                    }

                    data.append(data_payload)

                picsum_payload["data"] = data

                self.slots["slot_mini_statement_picsum_data"] = picsum_payload

                logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_MINI_STATEMENT_PICSUM) API...")
                picsum_response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_MINI_STATEMENT_PICSUM")
                slot_picsum_api_response = picsum_response.json()
                picsum_status_code = picsum_response.status_code
                logger.debug(f"API response is {slot_picsum_api_response}")

                logger.debug(f"Status Code: {picsum_status_code}")
                if picsum_status_code == 200:
                    if slot_picsum_api_response.get("result"):
                        picsum_link = slot_picsum_api_response.get("result")
                        status = "success"

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"
    
    if status == "error":
      slot_abort = "yes"

    self.slots["slot_mini_statement_picsum_link"] = picsum_link
    self.slots["slot_mini_statement_picsum_status"] = status