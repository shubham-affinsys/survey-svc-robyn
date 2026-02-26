#wrapper
from core.utils import wrappers
from ..utils import util_bb

import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    logger.info("In (wrapper_send_otp_to_mail) sending otp to mail....")

    user_email = self.slots["slot_user_email"]

    slot_email_otp = util_bb.generate_and_send_otp(user_email)

    self.slots["slot_email_otp"] = slot_email_otp