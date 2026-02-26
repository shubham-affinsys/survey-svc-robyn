#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    intent = self.slots.get("intent")
    intent = intent[0]

    intent_maping = {
      "tvBill" : "DTH_PROVIDER",
      "electricityBill" : "ELECTRICITY_PROVIDER",
      "internetBill" : "INTERNET_PROVIDER",
      "waterBill" : "WATER_PROVIDER",
      "travelBill" : "TRAVEL_PROVIDER",
      "walletTransfer" : "WALLET_PROVIDER",
      "airtimePurchase" : "AIRTIME_PROVIDER"
     }

    provider = intent_maping.get(intent, None)

    if provider:
      self.slots["slot_provider_type"] = provider