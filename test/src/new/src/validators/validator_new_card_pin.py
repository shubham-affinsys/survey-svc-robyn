from core.utils import validators
import logging
import re

MAX_RETRIES_LIMIT = 3
PIN_REGEX = r"^(?P<main>\d{4})$"  

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class CardPinValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        existing_pin = self.slots.get("slot_existing_card_pin", "")
        new_pin = self.value
        status = "failure"

        logger.debug(f"[CardPinValidator] Starting validation.")

        if any(pin.lower() in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"] 
               for pin in [existing_pin, new_pin]):
            logger.info("[CardPinValidator] Abort keyword detected. Ending flow.")
            status = "abort"
            await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

        elif re.fullmatch(PIN_REGEX, existing_pin) and re.fullmatch(PIN_REGEX, new_pin):
            logger.debug("[CardPinValidator] Both PINs match format requirements.")
            if existing_pin != new_pin:
                logger.info("[CardPinValidator] New PIN is different from existing PIN. Validation successful.")
                status = "success"
            else:
                logger.warning("[CardPinValidator] New PIN matches with the existing PIN.")
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_same_new_cardpin",
                    max_retries_reached_utter="utter_max_retries_reached_pin"
                )
        else:
            logger.warning("[CardPinValidator] One or both PINs failed format validation.")
            await self.validation_failure(
                max_retries=MAX_RETRIES_LIMIT,
                validation_failure_utter="utter_invalid_pin",
                max_retries_reached_utter="utter_max_retries_reached_pin"
            )

        logger.debug(f"[CardPinValidator] Validation completed. Final status: '{status}'")