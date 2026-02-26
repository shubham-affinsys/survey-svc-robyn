import os
import logging
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "bankbuddy.jpeg")
path = os.path.abspath(__file__)
pdf_path = os.path.join(os.path.dirname(path), "loan.pdf")

def account_opening_successful_email_template_loan(**kwargs):
    email_body = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Loan Approval & Disbursement</title>
    </head>
    <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 10px;">
        <table align="center" border="0" cellpadding="0" cellspacing="0" width="900">
            <tr>
                <td align="left" style="padding: 20px;">
                    <img style="width:30%; height:30%; object-fit:contain;" alt="BankBuddy logo" src="cid:my_inline_image">
                </td>
            </tr>
            <tr>
                <td style="padding-left: 40px; padding-right: 40px;">
                    <p style="font-size: 14px;"><strong>Dear Customer,</strong></p>
                    <p style="font-size: 14px; line-height: 1.6;">
                        We are pleased to inform you that your Commercial Vehicle Financing Loan has been successfully approved and disbursed. The loan amount has been credited to your designated account, and you can now proceed with your vehicle purchase as planned.
                    </p>
                    <p style="font-size: 14px;"><strong>Loan Details</strong></p>
                    <p style="font-size: 14px;"><strong>Loan Account Number:</strong> 2567 8945 1123 6789</p>
                    <p style="font-size: 14px;"><strong>Loan Amount:</strong> KES 1,000,000</p>
                    <p style="font-size: 14px;"><strong>Disbursement Date:</strong> September 12, 2025</p>
                    <p style="font-size: 14px;"><strong>Repayment Tenure:</strong> 48 months</p>
                    <p style="font-size: 14px;"><strong>Monthly EMI:</strong> KES 17,500</p>
                    <p style="font-size: 14px;"><strong>Interest Rate:</strong> 7.5% p.a.</p>
                    <br>
                    <p style="font-size: 14px;"><strong>Next Steps</strong></p>
                    <ul style="font-size: 14px; line-height: 1.6;">
                        <li><strong>Loan Repayment –</strong> Your EMI payments will be auto-debited from your registered account (Account No. 8745 2234 5678 9102) starting from April 1, 2025. Ensure sufficient balance for smooth processing.</li>
                        <li><strong>Insurance & Registration –</strong> Kindly complete the vehicle registration and insurance formalities as per loan agreement terms.</li>
                        <li><strong>Track Loan Status –</strong> You can view your loan details, repayment schedule, and statements through the BankBuddy mobile app or online portal at <a href="https://www.bankbuddy.ai">www.bankbuddy.ai</a>.</li>
                    </ul>
                    <br>
                    <p style="font-size: 14px; line-height: 1.6;">
                        For any queries, please contact our loan support team at <a href="mailto:loansupport@bankbuddy.ai">loansupport@bankbuddy.ai</a> or call <strong>+1-855-674-2201</strong>.
                    </p>
                    <p style="font-size: 14px; line-height: 1.6;">
                        Thank you for choosing BankBuddy for your financing needs. We look forward to supporting your business growth!
                    </p>
                    <p style="font-size: 14px;"><strong>Best regards,</strong></p>
                    <p style="font-size: 14px;"><strong>BankBuddy Loan Support Team</strong></p>
                    <p style="font-size: 14px;">loansupport@bankbuddy.ai | +1-855-674-2201</p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return email_body.strip()

def send_email_template_account_successful_loan(email_address,**kwargs):
    logger.info("Sending Commercial Vehicle Financing Loan approval email to customer ✅")
    msg = EmailMultiAlternatives(
        subject="Confirmation & Disbursement of Your Commercial Vehicle Financing Loan",
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )

    html_content = account_opening_successful_email_template_loan(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(pdf_path, "rb") as pdf_file:
            fileContent = pdf_file.read()
            msg.attach("loan.pdf", fileContent, "application/pdf")
    except Exception as e:
        logger.error("Error attaching PDF: %s", e)
    try:
        with open(IMAGE_PATH, "rb") as img_file:
            img = MIMEImage(img_file.read())
            img.add_header("Content-ID", "<my_inline_image>")
            img.add_header("Content-Disposition", "inline", filename="bankbuddy.jpeg")
            msg.attach(img)
    except Exception as e:
        logger.error("Error attaching inline image: %s", e)

    msg.send()
    return True