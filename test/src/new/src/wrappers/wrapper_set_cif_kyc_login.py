#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):


    slot_is_authenticated_response = self.slots["slot_is_authenticated_response"]

    slot_user_cif = slot_is_authenticated_response.get('cif')
    slot_user_name = slot_is_authenticated_response.get('user_details').get('cust_name')
    slot_kyc_level = "level" + str(slot_is_authenticated_response.get('kyc_level'))
    slot_login = "yes"

    slot_user_rmn = self.slots.get("slot_user_rmn")

    self.slots["slot_login"] = slot_login
    self.slots["slot_user_cif"] = slot_user_cif
    self.slots["slot_user_name"] = slot_user_name
    self.slots["slot_kyc_level"] = slot_kyc_level
    self.slots["slot_user_rmn"] = slot_user_rmn

    logger.info("kyc level has been set")