import sys
import os
from datetime import datetime
import logging
from string import Template
import pytz
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives
from ..v1_format_date import format_custom_date
from ....external_api.config.core_config import TIME_STAMP
# from ...external_api.config.journey_config import HEADER_LOGO_URL

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "hfc_logo.png")

def account_verification_email_template(**kwargs):
    email_body = Template(
        """<!DOCTYPE html>
<html lang="en">
 
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Account Opening</title>
</head>
 
<body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px;">
    <table align="center" border="0" cellpadding="0" cellspacing="0" width="900">
        <tr>
            <td align="left" style="padding: 20px; color: white;">
                <img style="width:25%; height:25%;object-fit:contain;" alt="hfc logo" src="cid:my_inline_image">
            </td>
        </tr>
        <tr>
            <td style="padding-left: 40px; padding-right: 40px; padding-bottom: 40px;">
                <p style="font-size: 14px;"><strong>Dear $customer_name,</strong></p>
                <p style="font-size: 14px; line-height: 1.6;">
                    Thank you for choosing HFC Ltd for your banking needs. We appreciate your interest and the time
                    you've taken to apply for a new account with us.
                </p>
                <p style="font-size: 14px; line-height: 1.6;">
                    At this stage, your application <strong>Ref $internal_reference</strong> is pending further
                    verification. Our team
                    is working diligently to review the details, and we may require some additional time to complete
                    this process.
                </p>
 
                <p style="font-size: 14px; line-height: 1.6;">
                    We will notify you as soon as the verification is complete and provide an update on the status of
                    your application. If we require any further information or documentation from you, one of our
                    representatives will reach out to you.
                </p>
 
                <p style="font-size: 14px; line-height: 1.6;">
                    Thank you for your patience and understanding. Should you have any questions in the meantime, please
                    feel free to contact us at <strong>$customer_support_email </strong>or <strong>$customer_support_phone</strong>.
                </p>
               
                <p style="font-size: 14px; line-height: 1.6;">
                    We look forward to welcoming you to the HFC Ltd family soon.
                </p>
 
                <p style="font-size: 14px; line-height: 1.6;">
                    <strong>Best Regards,<br>
                    HFC Limited <br>Customer Support Team</strong>
                </p>
            </td>
        </tr>
    </table>
</body>
 
</html>
"""
    )
    return email_body.safe_substitute(**kwargs).strip()


def send_email_template_account_verification(email_address, **kwargs):
    logger.info("Sending Account verification email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Update on Your Account Application with HFC Ltd"),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    kwargs["date"] = format_custom_date()
    kwargs["submission_date"] = datetime.now(pytz.timezone(TIME_STAMP)).strftime("%d-%m-%y")
    html_content = account_verification_email_template(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(IMAGE_PATH, "rb") as img_file:
            img = MIMEImage(img_file.read())

            img.add_header("Content-ID", "<my_inline_image>")
            img.add_header("Content-Disposition", "inline", filename="logo.png")
            msg.attach(img)
    except Exception as e:
        logger.error("Error attaching inline image: %s", e)
    
    msg.send()
    return True
