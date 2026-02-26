#wrapper
from core.utils import wrappers
import logging
from datetime import date, datetime
from dateutil.relativedelta import relativedelta

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    logger.info("In (wrapper_insurance_premium_calculation) calculate and fechting the insurance premium....")

    slot_abort = "no"

    api_response = self.call_api(api_name="API_EXT_INSURANCE_PREMIUM_CALCULATION")
    response = api_response.json()
    logger.debug(f"API Response: {response}")

    status = response["status"]

    if status == "success":
      logger.debug(f"API response successfull with status: {status}")
      slot_currency = response["premiumDetails"].get("currency")
      slot_gross_premium = response["premiumDetails"].get("grossPremium")
      slot_vat = response["premiumDetails"]["taxes"].get("taxAmount")
      slot_total_cost = response["premiumDetails"].get("totalPayable")
      slot_abort = "no"
    else:
      logger.debug(f"API response unsuccessfull with status: {status}")
      slot_currency = "N/A"
      slot_gross_premium = "N/A"
      slot_vat = "N/A"
      slot_total_cost = "N/A"
      slot_abort = "yes"

    
    if self.slots["slot_start_date"] == "today":
        start_date = date.today().strftime("%d/%m/%Y")
    
    elif self.slots["slot_start_date"] == "Future Date":
        start_date = self.slots["slot_future_date"]

    policy_duration = int(self.slots["slot_duration_of_cover"].split(" ")[0])
    start_date_obj = datetime.strptime(start_date, "%d/%m/%Y")
    end_date = start_date_obj + relativedelta(months=policy_duration)
    end_date = end_date.strftime("%d/%m/%Y")

    self.slots["slot_abort"] = slot_abort
    
    self.slots["slot_gross_premium"] = slot_gross_premium
    self.slots["slot_vat"] = slot_vat
    self.slots["slot_total_cost"] = slot_total_cost