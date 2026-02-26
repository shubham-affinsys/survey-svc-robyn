#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_loan_history) fetching the loan history...")

    user_intent = self.slots["slot_loan_intent"].lower()

    slot_intent = ""

    slot_abort = "no"

    api_response = self.call_api(api_name="API_EXT_LOAN_HISTORY")
    response = list(api_response.json())

    slot_loan_history = ""

    if user_intent == "cancel" or user_intent == "exit":
        slot_abort = "yes"
        
    else:
        for res in response:
            if user_intent == "all":
                if res.get("status").lower() == "active":
                    slot_loan_history += f"🆔 Loan ID: {res.get('loanId')}\n🏷️ Type: {res.get('type')}\n💰 Amount:: ₹{res.get('amount')}\n🔍 Status: {res.get('status')}\n📆 Start Date: {res.get('startDate')}\n📈 EMI: ₹{res.get('emi')}\nNext Due Date: {res.get('nextDueDate')}\n--------------------------------\n"
                else:
                    slot_loan_history += f"🆔 Loan ID: {res.get('loanId')}\n🏷️ Type: {res.get('type')}\n💰 Amount:: ₹{res.get('amount')}\n🔍 Status: {res.get('status')}\n📆 Start Date: {res.get('startDate')}\n📆 End Date: {res.get('endDate')}\nTotal Paid: ₹{res.get('totalPaid')}\n--------------------------------\n"
            elif user_intent == "loanid":
                user_loanid = self.slots["slot_user_loanid"]
                if user_loanid == res.get('loanId'):
                    if res.get("status").lower() == "active":
                        slot_loan_history += f"🆔 Loan ID: {res.get('loanId')}\n🏷️ Type: {res.get('type')}\n💰 Amount:: ₹{res.get('amount')}\n🔍 Status: {res.get('status')}\n📆 Start Date: {res.get('startDate')}\n📈 EMI: ₹{res.get('emi')}\nNext Due Date: {res.get('nextDueDate')}\n--------------------------------\n"
                    else:
                        slot_loan_history += f"🆔 Loan ID: {res.get('loanId')}\n🏷️ Type: {res.get('type')}\n💰 Amount:: ₹{res.get('amount')}\n🔍 Status: {res.get('status')}\n📆 Start Date: {res.get('startDate')}\n📆 End Date: {res.get('endDate')}\nTotal Paid: ₹{res.get('totalPaid')}\n--------------------------------\n"
                break

        


    self.slots["slot_abort"] = slot_abort
    self.slots["slot_loan_history"] = slot_loan_history