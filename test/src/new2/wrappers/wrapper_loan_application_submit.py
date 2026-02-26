#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    slot_request_body = {
      "loanType": self.slots["slot_loan_type"],
      "fullname": self.slots["slot_user_name"],
      "age": self.slots["slot_user_age"],
      "employmentType": self.slots["slot_user_employment_type"],
      "monthlyIncome": self.slots["slot_user_avg_income"],
      "loanAmount": self.slots["slot_required_loan_amount"],
      "tenure": self.slots["slot_repayment_tenure"],
      "pan": self.slots["slot_pan_number"],
      "mobile": self.slots["slot_user_mobile_number"],
      "email": self.slots["slot_user_email"],
      "verified": True
    }

    self.slots["slot_request_body"] = slot_request_body

    slot_abort = "no"
    slot_application_status = ""

    try:

      response = self.call_api(api_name="API_EXT_LOAN_APPLICATION_SUBMIT")
      api_response = response.json()

      slot_statusCode = api_response["status"].get("statusCode")

      if slot_statusCode == 200:
        slot_application_status = api_response["applicationStatus"]
        self.slots["slot_loanid"] = api_response["loanId"]
        self.slots["slot_message"] = api_response["message"]
        slot_abort = "no"
      else:
        slot_application_status = "Failed"
        slot_abort = "yes"
    
    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "API Failed")
      slot_abort = "yes"
      slot_application_status = "Failed"

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_application_status"] = slot_application_status