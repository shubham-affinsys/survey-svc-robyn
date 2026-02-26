#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots["slot_loan_emi"] = str(float(self.slots.get("slot_required_loan_amount", "1.00")) / float(self.slots.get("slot_repayment_tenure", "1.00")))