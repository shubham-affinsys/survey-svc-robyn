import logging
from core.utils import validators
from core.utils.exceptions import FlowEndNotifier
from django.core.exceptions import ValidationError

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class CancelRequestValidator(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_input = (self.value or "").strip()

        try:
            # Detect cancel keywords
            if user_input.lower() in ["cancel", "no", "exit"]:
                logger.info("❌ User requested cancellation.")

                login_status = str(self.slots.get("slot_login_status", "")).lower()
                logger.debug(f"Detected login status: {login_status}")

                # Choose correct cancel utterance
                if login_status == "logged in":
                    utter_to_use = "utter_service_validation_cancel"
                else:
                    utter_to_use = "utter_logout_service_validation_cancel"

                logger.info(f"🔹 Triggering utter: {utter_to_use}")

                # End flow
                # await self.validation_failure(
                #     flow_end=True,
                #     flow_end_utter=utter_to_use
                # )
                # raise

            # Continue normally if not cancel
            logger.info("✔️ No cancellation detected – continuing the flow.")

        except Exception as e:

            # Let expected exceptions propagate
            if isinstance(e, FlowEndNotifier):
                raise

            if isinstance(e, ValidationError):
                raise

            # Unexpected exception → log & cancel with default message
            logger.exception("Exception in CancelRequestValidator")

            await self.validation_failure(
                flow_end=True,
                flow_end_utter="utter_service_validation_cancel"
            )