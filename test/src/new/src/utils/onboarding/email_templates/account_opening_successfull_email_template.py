import os
import sys
from datetime import datetime
import logging
from string import Template
import pytz
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives
# from ...onboarding_extension.services.misc.format_date import format_custom_date
from ..v1_format_date import format_custom_date
from ....external_api.config.core_config import TIME_STAMP
# from ...external_api.config.journey_config import HEADER_LOGO_URL

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "hfc_logo.png")

def account_opening_successful_email_template(**kwargs):
    email_body = Template(
        """<!-- enter html here -->
<!DOCTYPE html>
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
                <img style="width:30%; height:30%;object-fit:contain;" alt="hfc logo"
                    src="cid:my_inline_image">
            </td>
        </tr>
        <tr>
            <td style="padding-left: 40px; padding-right: 40px;">
                <p style="font-size: 14px;"><strong>Dear $customer_name,</strong></p>
                <p style="font-size: 14px; line-height: 1.6;">
                    Congratulations on successfully opening your new account with us! We are thrilled to have you as
                    part of our HFC Ltd family. Here's everything you need to get started and enjoy the full benefits of
                    your new account.
                </p>

                <p style="font-size: 14px;"><strong>Your New Account Number:</strong> $account_number</p>
                <br>
                <p style="font-size: 14px;"><strong>Deposit Methods:</strong></p>
                <p style="font-size: 14px;">
                    You can conveniently fund your account using the following methods:
                </p>
                <ul style="font-size: 14px; line-height: 1.6;">
                    <li><strong>Direct M-Pesa Deposits:</strong> A simple, instant way to deposit funds directly from
                        your M-Pesa account. The deposit link has been shared to your phone.</li>
                    <li><strong>Mobile Money Deposit (Paybill):</strong> Use Paybill number <strong>100400</strong>,
                        followed by your
                        account number <strong>$account_number</strong>, to deposit directly from your mobile phone.
                    </li>
                    <li><strong>RTGS/SWIFT Remittance:</strong> For larger transfers, you can use the RTGS/Swift method.
                        Please input your account number and use the HFC Swift Code: <strong>HFCKKENAXXX</strong>.</li>
                </ul>
                <br>
                <p style="font-size: 14px;">
                    <strong>Based on your requested account banking preferences, you will be required to deposit:</strong>
                </p>
                <ul style="font-size: 14px; line-height: 1.6;">
                    <li>$account_category account:<strong> KES $amount</strong></li>
                </ul>
                <br>
                <p style="font-size: 14px;"><strong>Your Relationship Person: </strong>
                </p>
                <p style="font-size: 14px; line-height: 1.6;">
                    For any personalized assistance, feel free to reach out to <strong>$manager_name</strong>,
                    your dedicated Relationship Manager at our <strong>$branch_name</strong> branch. You can contact them
                    directly
                    at <strong>$manager_email</strong>.
                </p>
                <br>
                <p style="font-size: 14px;"><strong>Transact Anywhere, Anytime!</strong>
                </p>
                <p style="font-size: 14px; line-height: 1.6;">
                    You can enjoy seamless transactions from any location, whether it's through online banking, your
                    mobile phone, or our extensive ATM network. Your new account is designed to make banking easier for
                    you.
                </p>
                <p style="font-size: 14px;line-height: 1.6;">
                    We're here to support your financial journey every step of the way. Should you have any questions or
                    need further assistance, don't hesitate to reach out. </strong>.
                </p>
                <p style="font-size: 14px; line-height: 1.6;"><strong>Welcome Aboard!</strong>
                </p>
                <br>
                <p style="font-size: 14px; line-height: 1.6;">
                    Best Regards,<br>
                    <strong>HFC Limited</strong> <br>Customer Support Team
                </p>
            </td>
        </tr>
    </table>
</body>

</html>
"""
    )
    return email_body.safe_substitute(**kwargs).strip()


def send_email_template_account_successful(email_address, **kwargs):
    logger.info("Sending Account Opening successfull email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Welcome to Your New HFC Ltd Account—Let’s Get Started! "),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    kwargs["date"] = format_custom_date()
    kwargs["submission_date"] = datetime.now(pytz.timezone(TIME_STAMP)).strftime("%d-%m-%y")
    
    html_content = account_opening_successful_email_template(**kwargs)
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
