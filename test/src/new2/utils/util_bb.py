import smtplib
import numpy as np
from email.message import EmailMessage

import logging

logger = logging.getLogger(__name__)


def generate_and_send_otp(to_mail):
    logger.info("In (send_otp(to_mail)) function sending otp to mail.....")
    
    otp = str(np.random.randint(100000, 999999))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    from_mail = FROM_EMAIL
    mlp = EMAIL_PWD
    server.login(from_mail, mlp)

    msg = EmailMessage()
    msg["Subject"] = "OTP Verification"
    msg["From"] = from_mail
    msg["To"] = to_mail

    msg.set_content("Your OTP is: " + otp)
    server.send_message(msg)
    return otp