import os
import logging
from string import Template
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "bok_logo.png")
path = os.path.abspath(__file__)
pdf_path = os.path.join(os.path.dirname(path), "corporate.pdf")


def account_opening_successful_email_template_corporate(**kwargs):
    email_body = Template(
        """<!-- enter html here -->
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Corporate Account Opening</title>
</head>

<body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px;">
    <table align="center" border="0" cellpadding="0" cellspacing="0" width="900">
        <tr>
            <td align="left" style="padding: 20px;">
                <img style="width:30%; height:30%; object-fit:contain;" alt="BankBuddy logo"
                    src="cid:my_inline_image">
            </td>
        </tr>
        <tr>
            <td style="padding-left: 40px; padding-right: 40px;">
                <p style="font-size: 14px;"><strong>Dear Customer,</strong></p>
                <p style="font-size: 14px; line-height: 1.6;">
                    We are pleased to confirm that your corporate account with BankBuddy has been successfully opened.
                    Your business can now access our secure and intelligent banking services for seamless financial
                    transactions and account management.
                </p>
                <p style="font-size: 14px;"><strong>Account Details</strong></p>
                <p style="font-size: 14px;"><strong>Company Name:</strong> Anderson Tech Solutions</p>
                <p style="font-size: 14px;"><strong>Account Number:</strong> 7894 5623 1123 4567</p>
                <p style="font-size: 14px;"><strong>Registered Email:</strong> finance@andersontech.com</p>
                <p style="font-size: 14px;"><strong>Account Type:</strong> Corporate Business Account</p>
                <p style="font-size: 14px;"><strong>Branch Name:</strong> Downtown Financial Center</p>
                <p style="font-size: 14px;"><strong>IFSC/SWIFT Code:</strong> BBY67890</p>
                <br>
                <p style="font-size: 14px;"><strong>Next Steps</strong></p>
                <ul style="font-size: 14px; line-height: 1.6;">
                    <li><strong>Log in to Your Account –</strong> Access your corporate dashboard via the BankBuddy
                        online portal or mobile app.</li>
                    <li><strong>Set Up User Roles & Permissions –</strong> Manage access for authorized personnel to
                        ensure secure transactions.</li>
                    <li><strong>Explore Banking Services –</strong> Enjoy bulk payments, payroll processing, invoicing,
                        and more tailored to your business needs.</li>
                </ul>
                <br>
                <p style="font-size: 14px; line-height: 1.6;">
                    For any assistance, please contact our dedicated corporate banking support team at
                    <a href="mailto:corporatesupport@bankbuddy.ai">corporatesupport@bankbuddy.ai</a> or call
                    <strong>+1-855-674-2201</strong>.
                </p>
                <p style="font-size: 14px; line-height: 1.6;">
                    Thank you for choosing BankBuddy as your banking partner. We look forward to supporting your
                    business growth!
                </p>
                <p style="font-size: 14px;"><strong>Best regards,</strong></p>
                <p style="font-size: 14px;"><strong>BankBuddy Corporate Banking Team</strong></p>
                <p style="font-size: 14px;">corporatesupport@bankbuddy.ai | +1-855-674-2201</p>
            </td>
        </tr>
    </table>
</body>

</html>
"""
    )
    return email_body.safe_substitute(**kwargs).strip()


def send_email_template_account_successful_corporate(email_address, **kwargs):
    logger.info("Sending Corporate Account Opening successful email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Confirmation of Your Corporate Account Opening with BOK"),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )

    html_content = account_opening_successful_email_template_corporate(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    # try:
    #     with open(pdf_path, "rb") as pdf_file:
    #         fileContent = pdf_file.read()
    #         msg.attach("corporate.pdf", fileContent, "application/pdf")
    # except Exception as e:
    #     logger.error("Error attaching PDF: %s", e)
    try:
        with open(IMAGE_PATH, "rb") as img_file:
            img = MIMEImage(img_file.read())
            img.add_header("Content-ID", "<my_inline_image>")
            img.add_header("Content-Disposition", "inline", filename="bok_logo.png")
            msg.attach(img)
    except Exception as e:
        logger.error("Error attaching inline image: %s", e)

    msg.send()
    return True
