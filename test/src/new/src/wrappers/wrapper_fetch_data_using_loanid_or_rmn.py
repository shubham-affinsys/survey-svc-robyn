#wrapper
from core.utils import wrappers

import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_fetch_data_using_loanid_or_rmn) to get Loan related data...")

    user_loanid = str(self.slots['slot_rmn_or_loanid'])
    user_rmn = str(self.slots['slot_rmn_or_loanid'])

    slot_abort = "no"

    logger.debug(f"Calling (API_EXT_ACCOUNT_SERVICE_ACCOUNT_BALANCE) API...")
    try:
      response = self.call_api(api_name="API_EXT_LOAN_STATUS")
      api_response = response.json()

      logger.debug(f"API response is {api_response}")
      status = api_response["status"].get("isSuccess")

      logger.debug(f"Status Code: {status}")
      if status == 200:
        slot_loanid = api_response["data"].get("loanId")
        slot_user_rmn = api_response["data"].get("registeredMobileNumber")
        if slot_loanid == user_loanid or slot_user_rmn == user_rmn:
          customerDetails = api_response["data"]

          self.slots['slot_loanid'] = slot_loanid
          self.slots["slot_user_rmn"] = slot_user_rmn
    
          self.slots["slot_name"] = customerDetails["applicantName"]
          self.slots["slot_loanType"] = customerDetails["loanType"]
          self.slots["slot_loanAmountRequested"] = customerDetails["loanAmountRequested"]
          self.slots["slot_applicationDate"] = customerDetails["applicationDate"]
          self.slots["slot_currentStatus"] = customerDetails["currentStatus"]
          slot_abort = "no"
        else:
          logger.debug("User LoanId or RMN not existed!!....")
          slot_abort = "yes"
      else:
        logger.debug("API Response is not successfull!!....")
        slot_abort = "yes"

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"

    self.slots["slot_abort"] = slot_abort

    logger.info(f"Validation complete. Slots: RMN={slot_user_rmn}, Abort={slot_abort}")