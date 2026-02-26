import sys
import os
from datetime import datetime
import logging
import pytz
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives
from ..v1_format_date import format_custom_date
from ....external_api.config.core_config import TIME_STAMP

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "mdb_logo.png")

def account_verification_email_template_sme():
    email_body = """
<!DOCTYPE html>
<html lang="en">
 
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SME Loan Application</title>
</head>
 
<body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px;">
    <table align="center" border="0" cellpadding="0" cellspacing="0" width="900">
        <tr>
            <td align="left" style="padding: 20px; color: white;">
                <img style="width:25%; height:25%;object-fit:contain;" alt="mdb logo" src="cid:my_inline_image">
            </td>
        </tr>
        <tr>
            <td style="padding-left: 40px; padding-right: 40px; padding-bottom: 40px;">
                <p style="font-size: 14px;"><strong>Dear Tafi Sheikh,</strong></p>
                <p style="font-size: 14px; line-height: 1.6;">
                    Thank you for choosing Midland Bank Limited (MDB) to support your entrepreneurial journey. 
                    We have successfully received your application for the MDB Start-up Loan. 
                    Our team will now review your submitted documents and business proposal as part of the evaluation process. 
                    A Relationship Manager may reach out if any additional information or clarifications are required.
                </p>
                <ul style="font-size: 14px; line-height: 1.6;">
                  <li><strong>Application Summary –</strong><br>
                    Application Reference No.: MDB-SME-2025-01457<br>
                    Applicant Name: Tafi Sheikh<br>
                    Proposed Loan Amount: AED 20,00,000<br>
                    Loan Purpose: Project Financing – Small Scale Manufacturing Unit<br>
                    Business Sector: Manufacturing<br>
                    Submission Date: 03 September 2025
                  </li>
                  <li><strong>Next Steps –</strong><br>
                    <ul>
                        <li><strong>Review & Verification:</strong> Our SME Credit team will verify your documents (NID, Trade License, TIN, bank statement, feasibility report).</li>
                        <li><strong>Eligibility & Assessment:</strong> We will assess business viability, repayment capacity, and compliance with Bangladesh Bank guidelines.</li>
                        <li><strong>Decision Communication:</strong> You will be notified via email and SMS once your application is approved, along with detailed loan terms and disbursement information.</li>
                    </ul>
                  </li>
                  <li><strong>Track Application –</strong> You may also track the status of your application anytime through the MDB NetBanking portal or by contacting your nearest branch.</li>
                  <li><strong>Support –</strong> For any queries regarding your loan application, please reach out to our SME Loan Support Team:<br>
                      📧 sme@midlandbankbd.com | ☎️ +880-9612-633633
                  </li>
                  <li><strong>Appreciation –</strong> We appreciate your trust in Midland Bank and look forward to being a part of your business success story.</li>
                  <li><strong>Best Regards –</strong> MDB SME Loan Support Team<br>
                      📧 sme@midlandbankbd.com | ☎️ +880-9612-633633
                  </li>
                </ul>
            </td>
        </tr>
    </table>
</body>
 
</html>
"""
    return email_body.strip()


def send_email_template_account_verification_sme(email_address,**kwargs):
    logger.info("Sending SME Loan Application email ✅")
    msg = EmailMultiAlternatives(
        subject="Your SME Loan Application Has Been Received – Midland Bank",
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    html_content = account_verification_email_template_sme()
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
