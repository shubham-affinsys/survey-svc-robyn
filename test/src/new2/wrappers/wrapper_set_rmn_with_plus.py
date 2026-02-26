#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    rmn = str(self.slots["slot_user_rmn"])
    length = len(rmn)

    if length == 10 and rmn[0] != '+':
        rmn = f"+{rmn}"
    elif length == 12 and rmn[0] != '+':
        rmn = f"+{rmn}"

    self.slots["slot_user_rmn"] = rmn