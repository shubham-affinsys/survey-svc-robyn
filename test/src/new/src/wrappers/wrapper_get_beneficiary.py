#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import BeneficiaryManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_get_beneficiary: Fetch an Existing Beneficiary...")

    
    account_number = str(self.slots.get("slot_beneficiary_account_number"))
    beneficiary = BeneficiaryManager()

    data, status = beneficiary.getBeneficiary(beneficiaries = self.slots.get("BENEFICIARIES"), account_number = account_number)
    
    if status == "success":
      self.slots["slot_beneficiary_name"] = data["beneficiaryName"]
      self.slots["slot_beneficiary_nick_name"] = data["beneficiaryNickName"]
      self.slots["slot_beneficiary_phone_number"] = data["beneficiaryPhoneNumber"]
      self.slots["slot_beneficiary_ifsc_code"] = data["beneficiaryIFSCCode"]
      self.slots["slot_beneficiary_account_number_masked"] = f"XXX XXX {account_number[-4:]}"

    self.slots["slot_beneficiary_status"] = status