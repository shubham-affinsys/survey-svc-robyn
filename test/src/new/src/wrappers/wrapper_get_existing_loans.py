#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_loan_history) fetching the loan history...")

    slot_intent = ""

    slot_abort = "no"

    api_response = self.call_api(api_name="API_EXT_LOAN_HISTORY")

    if api_response.status_code != 200:
        logger.error(f"{api_name} not working")

    response = list(api_response.json())
    
    slot_active_loans = []
    
    for res in response:
      
        if res["status"].lower() == "active":

            quick_reply = {
                "title" : f"Loan Type: {res['type']}, EMI: {res['emi']}",
                "type" : "payload",
                "payload" : str(res["emi"])
            }
            
            slot_active_loans.append(quick_reply)

    self.slots["slot_abort"] = slot_abort
    self.slots["slot_active_loans"] = slot_active_loans

    logger.info(f"active loans {slot_active_loans}")
    logger.info(f"{__name__} execuited successfully")