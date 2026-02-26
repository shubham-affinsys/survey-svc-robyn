#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import ProviderManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_get_provider: Fetch an Existing Provider...")

    provider_type = str(self.slots.get("slot_provider_type"))
    customer_id = str(self.slots.get("slot_provider_customer_id"))

    provider = ProviderManager()

    data, status = provider.getProvider(providers = self.slots.get(provider_type), customer_id = customer_id)
    
    if status == "success":
      self.slots["slot_provider_name"] = data["providerName"]
      self.slots["slot_provider_nick_name"] = data["providerNickName"]
      account_number = data["providerAccountNumber"]
      self.slots["slot_provider_account_number"] = account_number
      self.slots["slot_provider_account_number_masked"] = f"XXX XXX {account_number[-4:]}"
      

    self.slots["slot_provider_status"] = status