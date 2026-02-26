import logging
from core.utils import wrappers

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.info("In wrapper to call API_EXT_POST_EPP for Easy Payment Plan.")

        try:
            # Gather slot data
            amount = self.slots.get("slot_epp_amount")
            currency = self.slots.get("slot_epp_currency")
            description = self.slots.get("slot_epp_description")
            accountEnding = self.slots.get("slot_epp_accountEnding")
            date = self.slots.get("slot_epp_date")
            tenureMonths = self.slots.get("slot_epp_tenure", 6)  # default 6 months

            # Prepare API request body
            request_body = {
                "amount": amount,
                "currency": currency,
                "description": description,
                "accountEnding": accountEnding,
                "date": date,
                "tenureMonths": tenureMonths
            }

            logger.info(f"API_EXT_POST_EPP Request: {request_body}")

            # Mocked API call (replace with actual API call)
            # response = await self.call_api("API_EXT_POST_EPP", body=request_body)
            # Simulating response for now
            if amount and currency:
                response = {
                    "status": "success",
                    "message": "Easy Payment Plan created successfully.",
                    "eppId": "EPP123456789"
                }
            else:
                response = {
                    "status": "failure",
                    "message": "Invalid input data for EPP creation."
                }

            logger.info(f"API_EXT_POST_EPP Response: {response}")

            # Store status and EPP ID in slots
            self.slots["slot_epp_status"] = response.get("status", "failure")
            self.slots["slot_epp_id"] = response.get("eppId") if response.get("status") == "success" else None

        except Exception as e:
            logger.error(f"Error in Easy Payment Plan wrapper: {e}")
            self.slots["slot_epp_status"] = "failure"
            self.slots["slot_epp_id"] = None

        return {
            "status": self.slots.get("slot_epp_status"),
            "eppId": self.slots.get("slot_epp_id")
        }