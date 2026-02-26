#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import BeneficiaryManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_add_beneficiary: Adding a New Beneficiary...")

    name = str(self.slots.get("slot_beneficiary_name"))
    nick_name = str(self.slots.get("slot_beneficiary_nick_name"))
    phone_number = str(self.slots.get("slot_beneficiary_phone_number"))
    account_number = str(self.slots.get("slot_beneficiary_account_number"))
    ifsc_code = str(self.slots.get("slot_beneficiary_ifsc_code"))
    update = str(self.slots.get("slot_beneficiary_ifsc_code"))

    beneficiary = BeneficiaryManager()

    self.slots["BENEFICIARIES"], self.slots["slot_beneficiary_status"] = beneficiary.addBeneficiary(beneficiaries = self.slots.get("BENEFICIARIES"), account_number = account_number, name = name, nick_name = nick_name, phone_number = phone_number, ifsc_code = ifsc_code)

    if len(self.slots["BENEFICIARIES"]) > 2:
        self.slots["BENEFICIARIES"]["status"] = "not_empty"