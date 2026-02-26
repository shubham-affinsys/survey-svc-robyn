# validator.py
import logging
from core.utils import validators

logger = logging.getLogger(__name__)

class AmountValidator(validators.BaseValidator):
   
    MIN_TRANSFER_AMOUNT = 0.1
    MAX_RETRIES_LIMIT = 3
    CANCEL_KEYWORDS = {"cancel", "no", "none", "exit", "abort", "discontinue", "null"}

    async def __call__(self, *args, **kwargs):
        user_input = str(self.value).strip()

        if user_input.lower() in self.CANCEL_KEYWORDS:
            logger.info("User requested cancellation during amount entry.")
            await self.validation_failure(
                flow_end_utter="utter_service_cancel",
                flow_end=True
            )
            return

        try:
            normalized_input = user_input.replace(",", "")
            amount = float(normalized_input)

            if amount <= self.MIN_TRANSFER_AMOUNT:
                raise ValueError(f"Amount {amount} must be greater than {self.MIN_TRANSFER_AMOUNT}.")

            self.slots["slot_transfer_amount"] = amount
            logger.info(f"Valid amount set: {amount} (slot_transfer_amount)")

        except Exception as e:
            logger.warning(f"Invalid amount input '{user_input}': {e}")
            await self.validation_failure(
                max_retries=self.MAX_RETRIES_LIMIT,
                validation_failure_utter="utter_invalid_amount",
                max_retries_reached_utter="utter_max_retries"
            )

        self.slots["slot_amount"] = user_input