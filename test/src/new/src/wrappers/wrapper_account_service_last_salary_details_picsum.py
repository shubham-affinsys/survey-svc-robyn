#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_account_service_last_salary_details_picsum) to get Last Salary Details and genrate it's picsum")

    slot_abort = "no"
    account = self.slots.get("slot_selected_account_number")
    picsum_payload = {}
    picsum_link = ""
    status = "error"

    logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_LAST_SALARY_DETAILS) API...")
    try:
      response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_LAST_SALARY_DETAILS")
      slot_api_response = response.json()
      status_code = response.status_code
      logger.debug(f"API response is {slot_api_response}")

      logger.debug(f"Status Code: {status_code}")
      if status_code == 200:
        if slot_api_response.get("status") and slot_api_response.get("status")["errorCode"] == "000" and slot_api_response.get("data"):
          
          payload = self.slots.get("slot_accounts_list_payload")
          for data in payload:
            if data["payload"] == account:
              account_curr = data["curreny_code"]

          picsum_payload = {
                            "data": {
                                "amount": str(slot_api_response.get("data")["salaryAmount"]),
                                "date" : str(slot_api_response.get("data")["salaryCreditDate"]),
                                "account_no": ("XXX XXXX " + account[-4:]),
                                "account_curr": account_curr
                          }
          }
          self.slots["slot_last_salary_details_picsum_data"] = picsum_payload

          logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_LAST_SALARY_DETAILS_PICSUM) API...")
          picsum_response = self.call_api(api_name = "API_EXT_ACCOUNT_SERVICE_LAST_SALARY_DETAILS_PICSUM")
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

    self.slots["slot_last_salary_details_picsum_link"] = picsum_link
    self.slots["slot_last_salary_details_picsum_status"] = status