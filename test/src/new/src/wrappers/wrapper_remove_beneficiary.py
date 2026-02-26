#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import BeneficiaryManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_remove_beneficiary: Remove an Existing Beneficiary...")

    
    account_number = str(self.slots.get("slot_beneficiary_account_number"))
    beneficiary = BeneficiaryManager()

    data, status = beneficiary.removeBeneficiary(beneficiaries = self.slots.get("BENEFICIARIES"), account_number = account_number)
    if len(data) == 1 and data["status"] == "not_empty":
        data["status"] = "empty"
        
    self.slots["slot_beneficiary_status"] = status
    self.slots["BENEFICIARIES"] = data