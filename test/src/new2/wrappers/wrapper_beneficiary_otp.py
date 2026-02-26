# wrapper
from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        self.slots["slot_beneficiary_bot_otp"] = None
        self.slots["slot_otp_counter"] = 0

        otp = None
        counter = 0

        while counter < 3 and otp is None:
            try:
                logger.debug(f"Attempt {counter + 1}: Calling API_INT_OTP_SENDER...")
                api_response = self.call_api(api_name="API_INT_OTP_SENDER")

                response_status = api_response.status_code
                response = api_response.json()

                if response_status == 200 and response:
                    otp_status = response.get("status", {}).get("isSuccess", "")
                    logger.debug(f"API Response Status: {otp_status}, Full Response: {response}")

                    if otp_status == "True":
                        otp = response.get("otp")
                        break
                    else:
                        logger.warning("❌ OTP request failed, retrying...")
                else:
                    logger.error(f"Invalid API response. Status: {response_status}, Response: {response}")

            except Exception as e:
                logger.exception(f"Error while calling OTP API: {e}")

            counter += 1

        self.slots["slot_beneficiary_bot_otp"] = otp
        self.slots["slot_otp_counter"] = counter