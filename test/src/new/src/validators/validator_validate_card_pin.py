from core.utils import validators
import logging
import re

MAX_RETRIES_LIMIT = 3
PIN_REGEX = r"^(?P<main>\d{4})$"  

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class CardPinValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_pin = self.slots.get("slot_card_pin", "")
        user_re_pin = self.value
        status = "failure"

        logger.debug(f"[CardPinValidator] Starting validation.")

        # Abort keywords check
        if any(pin.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"] 
               for pin in [user_pin, user_re_pin]):
            logger.info("[CardPinValidator] Abort keyword detected. Ending flow.")
            status = "abort"
            await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

        # Format & match check
        elif re.fullmatch(PIN_REGEX, user_pin) and re.fullmatch(PIN_REGEX, user_re_pin):
            logger.debug("[CardPinValidator] Both PINs match format requirements.")
            if user_pin == user_re_pin:
                logger.info("[CardPinValidator] PINs match. Validation successful.")
                status = "success"
            else:
                logger.warning("[CardPinValidator] PIN mismatch detected.")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_card_pin_failed",
                    max_retries_reached_utter="utter_max_retries_reached_pin"
                )
        else:
            logger.warning("[CardPinValidator] One or both PINs failed format validation.")
            await self.validation_failure(
                max_retries=MAX_RETRIES_LIMIT,
                validation_failure_utter="utter_invalid_pin",
                max_retries_reached_utter="utter_max_retries_reached_pin"
            )

        self.slots["slot_card_pin_status"] = status
        logger.debug(f"[CardPinValidator] Validation completed. Final status: '{status}'")