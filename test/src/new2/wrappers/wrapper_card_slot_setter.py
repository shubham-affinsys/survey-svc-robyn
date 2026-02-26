#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    self.slots["slot_selected_user_card"] = None
    self.slots["slot_transfer_to_account_number"] = None
    self.slots["slot_all_accounts_payload"] = None