#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import ProviderManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_remove_provider: Remove an Existing Provider...")

    
    provider_type = str(self.slots.get("slot_provider_type"))
    customer_id = str(self.slots.get("slot_provider_customer_id"))

    provider = ProviderManager()

    data, status = provider.removeProvider(providers = self.slots.get(provider_type), customer_id = customer_id)
    if len(data) == 1 and data["status"] == "not_empty":
        data["status"] = "empty"
        
    self.slots["slot_provider_status"] = status
    self.slots[provider_type] = data