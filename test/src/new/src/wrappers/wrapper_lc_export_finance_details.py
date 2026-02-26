#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    profile = self.slots.get("slot_profile", {})
    lc_number = self.slots.get("slot_lc_number", "")

    lc_data = profile.get("lc_details", {}).get(lc_number, "").get("lc_data", {})

    invoice_value = float(lc_data.get("amount") or 0)
    eligible_finance_amount = invoice_value * 0.80
    estimated_cost = invoice_value * 0.02
    
    self.slots["slot_lc_export_invoice_value"] = invoice_value
    self.slots["slot_lc_export_eligible_finance_amount"] = eligible_finance_amount
    self.slots["slot_lc_export_estimated_cost"] = estimated_cost