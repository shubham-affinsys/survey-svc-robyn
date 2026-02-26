#wrapper
from core.utils import wrappers
import logging
from io import BytesIO
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime, timezone, timedelta
import requests
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587

    EMAIL_ADDRESS = "custserviceaffinsys@gmail.com"
    APP_PASSWORD = "rmjeszompcuvfcvm"  



    to_email = self.slots.get('slot_user_email')
    subject = self.slots.get('slot_email_subject')
    body = self.slots.get('slot_email_body')
    slot_pdf_file = self.slots.get('slot_pdf_file')
    slot_image_file = self.slots.get('slot_image_file')

    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    if slot_pdf_file:
        filename = slot_pdf_file.split('/')[-1]
        response = requests.get(slot_pdf_file)
        if response.ok:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(BytesIO(response.content).read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={filename}",
            )
            msg.attach(part)
        else:
            print(f"Failed to attach file to email code:{response.status_code}")

    if slot_image_file:
        filename = slot_image_file.split('/')[-1]
        response = requests.get(slot_image_file)
        if response.ok:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(BytesIO(response.content).read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={filename}",
            )
            msg.attach(part)
        else:
            print(f"Failed to attach file to email code:{response.status_code}")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, APP_PASSWORD)
            server.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")



    self.slots['slot_user_email']=None
    self.slots['slot_email_subnect']=None
    self.slots['slot_email_body']=None
    self.slots['slot_pdf_file']=None
    self.slots['slot_image_file']=None