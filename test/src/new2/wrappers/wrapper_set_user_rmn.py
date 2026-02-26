from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.debug("In Wrapper: Setting user RMN slots")

        channel_code = self.slots.get("channel_code", "").lower()
        channel_id = self.slots.get("channel_id", "")
        slot_user_rmn = self.slots.get("slot_user_rmn") or ""

        # Use channel_id only if channel is NOT webchat
        if channel_code != "webchat":
            slot_user_rmn = channel_id  # direct use, no '+' check here

        logger.debug(f"User mobile (raw) ---> {slot_user_rmn}")

        # Normalize RMN: ensure it starts with "+"
        if isinstance(slot_user_rmn, str) and slot_user_rmn and not slot_user_rmn.startswith("+"):
            slot_user_rmn = "+" + slot_user_rmn

        # Save updated RMN back to slots
        self.slots["slot_user_rmn"] = slot_user_rmn

        logger.debug(f"slot_user_rmn = {slot_user_rmn}")