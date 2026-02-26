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
pdf_path = os.path.join(os.path.dirname(path), "car_finance_contract.pdf")


def account_opening_successful_email_template_retail(email_address, account_number, **kwargs):
    email_body = Template(
        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Murabaha Finance Opening Confirmation</title>
        </head>
        <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px;">
            <table align="center" border="0" cellpadding="0" cellspacing="0" width="900">
            <tr>
                    <td align="left" style="padding: 20px; color: white;">
                        <img style="width:25%; height:25%;object-fit:contain;" alt="bok logo" src="cid:my_inline_image">
                    </td>
                </tr>
                <tr>
                    <td style="padding-left: 40px; padding-right: 40px;">
                        <p style="font-size: 14px;"><strong>Dear Customer,</strong></p>
                        <p style="font-size: 14px; line-height: 1.6;">
                            We are pleased to inform you that your Murabaha Finance has been successfully opened with BOK. 
                            You can now access our seamless and intelligent banking services across multiple channels.
                        </p>
                        <p style="font-size: 14px;">
                            Your Murabaha Finance details are as follows:
                        </p>
                        <p style="font-size: 14px;"><strong>Murabaha Finance Number:</strong> $account_number</p>
                        <p style="font-size: 14px;"><strong>Registered Email:</strong> $email_address</p>
                        <br>
                        <p style="font-size: 14px;">
                            To get started, simply log in using your registered credentials and explore our range of digital banking services.
                        </p>
                        <p style="font-size: 14px; line-height: 1.6;">
                            If you have any questions or need assistance, feel free to reach out to our support team at 
                            <a href="mailto:info@bok.sd">info@bok.sd</a> or call <strong>(+597) 471100</strong>.
                        </p>
                        <p style="font-size: 14px; line-height: 1.6;">
                            Thank you for choosing BOK. We look forward to serving you!
                        </p>
                        <br>
                        <p style="font-size: 14px; line-height: 1.6;">
                            Best Regards,<br>
                            <strong>BOK Khalidiya Team</strong> <br>
                            <a href="mailto:info@bok.sd">info@bok.sd</a> 
                        </p>
                    </td>
                </tr>
            </table>
        </body>
        </html>
        """
    )
    # Provide the account and email variables to the template substitution mapping
    template_vars = {"email_address": email_address, "account_number": account_number}
    # include any additional kwargs so callers can pass extra placeholders
    template_vars.update(kwargs)
    return email_body.safe_substitute(**template_vars).strip()


def send_email_template_account_successful_car_finance(email_address,account_number, **kwargs):
    logger.info("Sending Account Opening successfull email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Confirmation of Your Murabaha Finance Opening with BOK"),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    html_content = account_opening_successful_email_template_retail(email_address=email_address,account_number=account_number,**kwargs)
    msg.attach_alternative(html_content, "text/html")
    # try:
    #     with open(pdf_path, "rb") as pdf_file:
    #         fileContent = pdf_file.read()
    #         msg.attach("car_finance_contract.pdf", fileContent, "application/pdf")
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
