import requests
import json
import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

logger = logging.getLogger(__name__)


def send_sms(transaction_id, mobile, message, stage='SMS', log_transaction=None, *args, **kwargs):
    from metadata.client import get_journey_conf
    tenant = "hfc"
    SMS_BASE_URL = get_journey_conf(tenant, "sms_SMS_BASE_URL")
    SMS_SENDER = get_journey_conf(tenant, "sms_SMS_SENDER")
    SMTP_SERVER = get_journey_conf(tenant, "email_SMTP_SERVER")
    SMTP_PORT = get_journey_conf(tenant, "email_SMTP_PORT")
    SMTP_USER = get_journey_conf(tenant, "email_SMTP_USER")
    SMTP_PASSWORD = get_journey_conf(tenant, "email_SMTP_PASSWORD")
    EMAIL_SENDER = get_journey_conf(tenant, "email_SMTP_USER")
    logger.debug(f"server - {SMTP_SERVER}, port - {SMTP_PORT}, user - {SMTP_USER} , password - {SMTP_PASSWORD} ")
    logger.debug(f"mobile number --- {mobile}")
    logger.debug(f"message -- {message}")
    phone_regex = re.compile(r'^\+?1?\d{9,15}$')
    email_regex = re.compile(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$')
    final_message = (
        f"Dear Customer,\n"
        f"Your OTP is {message}.\n\n"
        "By receiving and using this OTP to progress the account opening process, you "
        "acknowledge having been informed, read and understood the content of HFC Ltd.’s data privacy statement.\n\n"
        "Regards,\n"
        "HFC Ltd"
    )
    logger.debug(f"final message - {final_message}")

    if phone_regex.match(mobile):
        logger.debug("Mobile is identified as a phone number.")
        url = f"{SMS_BASE_URL}/sendSMS"
        Headers = {
            "Content-Type": "application/json"
        }
        payload = {
            "id": transaction_id,
            "phone": mobile,
            "sender": SMS_SENDER,
            "text": final_message,
        }
        logger.debug(f"URL: {url}")
        # logger.debug(f"Payload: {json.dumps(payload, indent=4)}")
        response = requests.request("POST", url, data=json.dumps(payload), headers=Headers)
        logger.debug("Response")
        logger.debug(response.text)
        return response.text
    elif email_regex.match(mobile):
        logger.debug("Mobile is identified as an email address.")
        subject = "OTP Verification"
        try:
            msg = MIMEMultipart()
            msg['From'] = EMAIL_SENDER
            msg['To'] = mobile
            msg['Subject'] = subject
            msg.attach(MIMEText(final_message, 'plain'))
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            text = msg.as_string()
            server.sendmail(EMAIL_SENDER, mobile, text)
            server.quit()
            logger.debug("Email sent successfully.")
            return {"status": "success", "message": "Email sent successfully."}
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return {"status": "error", "message": str(e)}
    else:
        logger.error("Invalid mobile format: neither phone number nor email.")
        return {"error": "Invalid mobile format"}
