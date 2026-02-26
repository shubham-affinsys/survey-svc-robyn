#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    slot_request_body = {
      "fullName": self.slots["slot_user_name"],
      "age": self.slots["slot_user_age"],
      "employmentType": self.slots["slot_user_employment_type"],
      "loanType": self.slots["slot_loan_type"],
      "monthlyIncome": self.slots["slot_user_avg_income"],
      "existingLoans": self.slots["slot_user_existing_loan"]
    }

    self.slots["slot_request_body"] = slot_request_body

    slot_abort = "no"
    slot_eligible = "no"

    try:
      response = self.call_api(api_name="API_EXT_LOAN_ELIGIBILITY")
      api_reponse = response.json()

      slot_status_code = api_reponse["status"].get('statusCode')

      if slot_status_code == 200:
        eligible = api_reponse["eligible"]
        if eligible == True:
          slot_eligible = "yes"
          self.slots["slot_maxEligibleAmount"] = api_reponse["maxEligibleAmount"]
          self.slots["slot_interestRate"] = api_reponse["interestRate"]
        else:
          slot_eligible = "no"
          slot_abort = "yes"
      else:
        slot_abort = "yes"
        logger.debug("API response is not successfull...")
        
    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"

    self.slots["slot_abort"] = slot_abort
    self.slots['slot_eligible'] = slot_eligible