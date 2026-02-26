#wrapper
from core.utils import wrappers
from ..utils.util_beneficiaries import ProviderManager
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In wrapper_get_providers: Fetching All Providers...")

    provider_type = self.slots.get("slot_provider_type")
    provider = ProviderManager()

    data, status = provider.getProviders(providers = self.slots.get(provider_type))

    payload = []
    if status == "success":
      for customer_id, details in data.items():
        if customer_id != "status":
            payload.append({
                "title": f'{details["providerNickName"]} ({customer_id})',
                "type": "payload",
                "payload": customer_id
            })

    self.slots["slot_provider_status"] = status
    self.slots["slot_providers_list_payload"] = payload