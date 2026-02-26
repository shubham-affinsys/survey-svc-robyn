from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        # Initialize slots
        self.slots["slot_complaint_bot_generated_otp"] = None
        self.slots["slot_complaint_otp_counter"] = 0
        self.slots["slot_complaint_otp_status"] = "not generated"

        otp = None
        counter = 0
        max_retries = 3

        logger.info("Starting OTP generation process for complaint...")

        while counter < max_retries and otp is None:
            try:
                logger.debug(f"Attempt {counter + 1} to call OTP API")
                api_response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_OTP_GENERATOR")

                if api_response.status_code == 200:
                    response = api_response.json()
                    otp_status = response.get("status", {}).get("isSuccess", "False")

                    if otp_status == "True":
                        otp = response.get("otp")
                        logger.info("OTP successfully received.")
                        break
                    else:
                        logger.warning("OTP API returned failure status.")
                else:
                    logger.error(f"OTP API returned unexpected status code: {api_response.status_code}")

            except Exception as e:
                logger.exception(f"Exception occurred while calling OTP API: {str(e)}")

            counter += 1

        # Update slots
        self.slots["slot_complaint_bot_generated_otp"] = otp
        self.slots["slot_complaint_otp_counter"] = counter
        self.slots["slot_complaint_otp_status"] = "generated" if otp else "not generated"

        if otp:
            logger.debug(f"OTP stored in slot: {otp}")
        else:
            logger.error("Failed to generate OTP after maximum retries.")