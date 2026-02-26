#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import BeneficiaryManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_get_beneficiaries: Fetching All Beneficiaries...")

    beneficiary = BeneficiaryManager()

    data, status = beneficiary.getBeneficiaries(beneficiaries = self.slots.get("BENEFICIARIES"))

    payload = []
    if status == "success":
      for account, details in data.items():
        if account != "status":
            payload.append({
                "title": f'{details["beneficiaryNickName"]} (XXX XXX {account[-4:]})',
                "type": "payload",
                "payload": account
            })
        

    self.slots["slot_beneficiary_status"] = status
    self.slots["slot_beneficiaries_list_payload"] = payload