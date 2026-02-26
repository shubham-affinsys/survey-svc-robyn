# wrapper_send_otp_email.py
from core.utils import wrappers
import logging
import os
from dotenv import load_dotenv
from faker import Faker
import smtplib
from email.mime.text import MIMEText

logger = logging.getLogger(__name__)
fake = Faker()

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_send_otp_email) to send OTP to user's email...")

    slot_abort = "no"
    status = "error"
    otp = None
    recipient_email = "adityasharma422k5@gmail.com"

    try:
      load_dotenv()
      otp = fake.random_number(digits=6, fix_len=True)
      logger.debug(f"Generated OTP: {otp}")

      subject = "Your OTP Code"
      body = f"Your OTP is: {otp}"
      sender_email = "adityasharma422k5@example.com"
      sender_password = os.getenv("SMTP_PASSWORD")

      msg = MIMEText(body)
      msg["Subject"] = subject
      msg["From"] = sender_email
      msg["To"] = recipient_email

      logger.debug("Connecting to SMTP server...")
      with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)
        logger.debug("Email sent successfully.")
        status = "success"

      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Completed", "OTP Sent")

    except Exception as e:
      logger.error(f"Exception: {str(e)}")
      self.slots["slot_final_log_to_producer"] = self.log_stage("Final Response", "Goal Not Completed", "OTP Failed")
      slot_abort = "yes"

    if status == "error":
      slot_abort = "yes"

    self.slots["slot_generated_otp"] = str(otp)
    self.slots["slot_send_otp_status"] = status
    self.slots["slot_abort"] = slot_abort