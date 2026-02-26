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
IMAGE_PATH = os.path.join(BASE_DIR, "bok_logo.png")

def account_verification_email_template_pl(**kwargs):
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
                <img style="width:25%; height:25%;object-fit:contain;" alt="bok logo" src="cid:my_inline_image">
            </td>
        </tr>
        <tr>
            <td style="padding-left: 40px; padding-right: 40px; padding-bottom: 40px;">
                <p style="font-size: 14px;"><strong>Dear Customer,</strong></p>
                <p style="font-size: 14px; line-height: 1.6;">
                    Thank you for applying for an Personal Loan with BOK. We have successfully received your application and it is currently under review. Our loan processing team will carefully verify your submitted details and documents.
                </p>
                <ul style="font-size: 14px; line-height: 1.6;">
                  <li><strong>Application Details –</strong>  
                    Application Reference Number: PL-2025-001245<br>
                    Product: Personal Loan<br>
                    Requested Loan Amount: AED 500,000<br>
                    Requested Tenure: 36 months<br>
                    Submission Date: November 27, 2025
                  </li>
                  <li><strong>Next Steps –</strong> Our team will review your eligibility and documents (NID/Passport, Salary Slips, Bank Statements, Proof of Employment/Business). You may be contacted if additional documents or clarifications are required. Once approved, you will receive a Loan Sanction Letter and repayment schedule.</li>
                  <li><strong>Track Application –</strong> You can track your loan application status anytime through BOK’s mobile app or online portal using your Application Reference Number.</li>
                  <li><strong>Support –</strong> For any queries, please contact our support team at info@bok.net or call +880-9612-623623.</li>
                  <li><strong>Appreciation –</strong> Thank you for choosing BOK. We look forward to serving your financial needs.</li>
                  <li><strong>Best Regards –</strong> BOK Personal Loan Team<br>
                      📧 info@bok.net | ☎ +880-9612-623623
                  </li>
                </ul>

            </td>
        </tr>
    </table>
</body>
 
</html>
"""
    )
    return email_body.safe_substitute(**kwargs).strip()


def send_email_template_account_verification_pl(email_address, **kwargs):
    logger.info("Sending Account verification email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Your Personal Loan Application Has Been Received – BOK"),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    kwargs["date"] = format_custom_date()
    kwargs["submission_date"] = datetime.now(pytz.timezone(TIME_STAMP)).strftime("%d-%m-%y")
    html_content = account_verification_email_template_pl(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(IMAGE_PATH, "rb") as img_file:
            img = MIMEImage(img_file.read())

            img.add_header("Content-ID", "<my_inline_image>")
            img.add_header("Content-Disposition", "inline", filename="mdb_logo.png")
            msg.attach(img)
    except Exception as e:
        logger.error("Error attaching inline image: %s", e)
    
    msg.send()
    return True
