#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_loan_emi_calculate) to calculate EMI...")

    ## P = loan amount
    ## R = monthly interest rate (annualRate / 12 / 100)
    ## N = number of months

    P = float(self.slots["slot_loan_amount"].strip())
    R = float(self.slots["slot_loan_interest_rate"].strip())/12/100
    N = int(self.slots["slot_loan_tenure"].split(" ")[0].strip())

    slot_loan_EMI = (P * R * (1 + R) ** N) / ((1 + R) ** N - 1) ;  ## monthly
    slot_total_payable = slot_loan_EMI * N
    slot_total_interest = slot_total_payable - P

    self.slots["slot_loan_EMI"] = round(slot_loan_EMI, 2)
    self.slots["slot_total_interest"] = round(slot_total_interest, 2)
    self.slots["slot_total_payable"] = round(slot_total_payable, 2)