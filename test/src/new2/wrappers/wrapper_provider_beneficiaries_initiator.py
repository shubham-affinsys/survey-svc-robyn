#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.debug(f"<-----------------------wrapper_provider_beneficiaries_initiator----------------------->")

    self.slots["slot_provider_name_payload"] = None
    self.slots["slot_provider_nick_name_payload"] = None
    self.slots["slot_provider_account_number_payload"] = None
    self.slots["slot_provider_extra_data"] = None

    provider_type = self.slots.get("slot_provider_type")
    data = self.slots.get(provider_type, None)

    if provider_type == "DTH_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["DTH_PROVIDER"] = {
            "1001001001": {
                "providerName": "Sky UK",
                "providerNickName": "Home DTH",
                "providerAccountNumber": "SKYUK123456"
            },
            
            "1001001002": {
                "providerName": "Dish Network US",
                "providerNickName": "Living Room DTH",
                "providerAccountNumber": "DISHUS987654"
            },

            "status" : "not_empty"
        }
        return

    
    if provider_type == "ELECTRICITY_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["ELECTRICITY_PROVIDER"] = {
            "2002002001": {
                "providerName": "British Electricity",
                "providerNickName": "Home Electricity",
                "providerAccountNumber": "BG12345678"
            },

            "2002002002": {
                "providerName": "Con Edison US",
                "providerNickName": "Office Electricity",
                "providerAccountNumber": "CE98765432"
            },

            "status" : "not_empty"
        }
        return

    if provider_type == "INTERNET_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["INTERNET_PROVIDER"] = {
            "3003003001": {
                "providerName": "BT Broadband UK",
                "providerNickName": "Home Internet",
                "providerAccountNumber": "BT123456"
            },

            "3003003002": {
                "providerName": "Comcast Xfinity US",
                "providerNickName": "Office Internet",
                "providerAccountNumber": "CM987654"
            },

            "status" : "not_empty"
        }
        return
    
    if provider_type == "WATER_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["WATER_PROVIDER"] = {
            "4004004001": {
                "providerName": "Thames Water UK",
                "providerNickName": "Home Water",
                "providerAccountNumber": "TW123456"
            },

            "4004004002": {
                "providerName": "New York City Water US",
                "providerNickName": "Office Water",
                "providerAccountNumber": "NYC987654"
            },

            "status" : "not_empty"
        }
        return

    if provider_type == "TRAVEL_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["TRAVEL_PROVIDER"] = {
            "5005005001": {
                "providerName": "Expedia",
                "providerNickName": "Flight Bookings",
                "providerAccountNumber": "EXP112233"
            },

            "5005005002": {
                "providerName": "Booking.com",
                "providerNickName": "Hotel Bookings",
                "providerAccountNumber": "BK445566"
            },

            "status" : "not_empty"
        }
        return

    if provider_type == "WALLET_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["WALLET_PROVIDER"] = {
            "6006006001": {
                "providerName": "PayPal",
                "providerNickName": "Wallet Topup",
                "providerAccountNumber": "PP998877"
            },

            "6006006002": {
                "providerName": "Skrill",
                "providerNickName": "Wallet Recharge",
                "providerAccountNumber": "SK112233"
            },

            "status" : "not_empty"
        }
        return

    if provider_type == "AIRTIME_PROVIDER" and data is None:
        logger.debug(f"<----------------------{provider_type}------------------------>")
        self.slots["AIRTIME_PROVIDER"] = {
            "7007007001": {
                "providerName": "Vodafone International",
                "providerNickName": "Mobile Airtime",
                "providerAccountNumber": "VF99887766"
            },

            "7007007002": {
                "providerName": "AT&T US",
                "providerNickName": "Prepaid Topup",
                "providerAccountNumber": "ATT55667788"
            },

            "status" : "not_empty"
        }
        return

        logger.debug(f"<----------------------NONE------------------------>")