#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import ProviderManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_edit_provider: Edit an Existing Provider...")

    provider_type = str(self.slots.get("slot_provider_type"))

    name = str(self.slots.get("slot_provider_name"))
    nick_name = str(self.slots.get("slot_provider_nick_name"))
    customer_id = str(self.slots.get("slot_provider_customer_id"))
    account_number = str(self.slots.get("slot_provider_account_number"))

    provider = ProviderManager()

    self.slots[provider_type], self.slots["slot_provider_status"] = provider.editProvider(providers = self.slots.get(provider_type), account_number = account_number, name = name, nick_name = nick_name, customer_id = customer_id)