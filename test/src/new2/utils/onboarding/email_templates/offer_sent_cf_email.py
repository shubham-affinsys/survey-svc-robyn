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
pdf_path = os.path.join(os.path.dirname(path), "Murabaha_Financing_Offer.pdf")


def account_opening_successful_email_template_retail(email_address, **kwargs):
    email_body = Template(
        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Murabaha Financing Offer Confirmation</title>
            <style>
                body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px; }
                .container { max-width: 900px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
                .header { padding: 20px; text-align: center; border-bottom: 1px solid #e0e0e0; }
                .header img { width: 150px; height: auto; object-fit: contain; }
                .content { padding: 40px; }
                .greeting { font-size: 16px; font-weight: bold; margin-bottom: 20px; }
                .section { margin-bottom: 25px; }
                .section p { font-size: 14px; line-height: 1.6; margin: 10px 0; color: #333; }
                .highlight { font-weight: bold; color: #1a4d7a; }
                .action-list { margin: 20px 0; padding-left: 20px; }
                .action-list li { font-size: 14px; line-height: 1.8; margin: 10px 0; color: #333; }
                .footer { padding: 20px 40px; background-color: #f9f9f9; border-top: 1px solid #e0e0e0; text-align: center; }
                .footer p { font-size: 13px; color: #666; margin: 8px 0; }
                .contact-info { font-size: 13px; margin-top: 15px; }
                .contact-info a { color: #1a4d7a; text-decoration: none; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <img alt="Bank of Khartoum logo" src="cid:my_inline_image">
                </div>
                <div class="content">
                    <p class="greeting">Dear $customer_name,</p>
                    
                    <div class="section">
                        <p>We are pleased to inform you that your <span class="highlight">Murabaha financing request has been approved</span> by <span class="highlight">Bank of Khartoum</span>.</p>
                        <p>Please find attached your <span class="highlight">Murabaha Financing Offer</span>, which includes the approved financing amount, cost-plus-profit details, repayment schedule, and all related terms.</p>
                    </div>

                    <div class="section">
                        <p style="margin-bottom: 15px; font-weight: bold;">We kindly request you to:</p>
                        <ul class="action-list">
                            <li><span class="highlight">Review</span> the attached Offer thoroughly.</li>
                            <li><span class="highlight">Sign</span> the document where indicated.</li>
                            <li><span class="highlight">Return</span> the signed copy to us at your earliest convenience to proceed with the completion of the Murabaha transaction and the vehicle purchase process.</li>
                        </ul>
                    </div>

                    <div class="section">
                        <p>Should you require any clarification regarding the terms or have any questions, please feel free to contact us, and our team will be glad to assist you.</p>
                        <p>Thank you for choosing Bank of Khartoum. We look forward to finalizing your financing arrangement.</p>
                    </div>
                </div>
                
                <div class="footer">
                    <p style="font-weight: bold; margin-bottom: 15px;">Warm regards,</p>
                    <p style="font-weight: bold;">Bank of Khartoum</p>
                    <div class="contact-info">
                        <p>For assistance, contact us at:</p>
                        <p><a href="mailto:info@bok.sd">info@bok.sd</a> | Call: <strong>(+597) 471100</strong></p>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
    )
    # Provide the account and email variables to the template substitution mapping
    template_vars = {
        "email_address": email_address,
        "customer_name": kwargs.get("customer_name", "Valued Customer")
    }
    # include any additional kwargs so callers can pass extra placeholders
    template_vars.update(kwargs)
    return email_body.safe_substitute(**template_vars).strip()


def send_email_template_offer_successful_car_finance(email_address, **kwargs):
    logger.info("Sending Account Opening successfull email to customers ✅ - kwargs: %s", kwargs)
    msg = EmailMultiAlternatives(
        subject=kwargs.get("subject", "Murabaha Financing Approval & Offer Document – Action Required"),
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )
    html_content = account_opening_successful_email_template_retail(email_address=email_address,**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(pdf_path, "rb") as pdf_file:
            fileContent = pdf_file.read()
            msg.attach("Murabaha_Financing_Offer.pdf", fileContent, "application/pdf")
    except Exception as e:
        logger.error("Error attaching PDF: %s", e)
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
