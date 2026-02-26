import os
import logging
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "bok_logo.png")
path = os.path.abspath(__file__)
pdf_path = os.path.join(os.path.dirname(path), "Personal_Loan.pdf")


def account_opening_successful_email_template_personal_loan(**kwargs):
    email_body = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Personal Loan Approval & Disbursement</title>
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
                        We are pleased to inform you that your Personal Loan has been successfully approved and disbursed. The loan amount has been credited to your designated account.
                    </p>
                    <p style="font-size: 14px;"><strong>Loan Details</strong></p>
                    <p style="font-size: 14px;"><strong>Loan Account Number:</strong> 7845 1234 5678 9012</p>
                    <p style="font-size: 14px;"><strong>Loan Amount:</strong> AED 500,000</p>
                    <p style="font-size: 14px;"><strong>Disbursement Date:</strong> November 27, 2025</p>
                    <p style="font-size: 14px;"><strong>Repayment Tenure:</strong> 36 Months</p>
                    <p style="font-size: 14px;"><strong>Monthly EMI:</strong> AED 15,200</p>
                    <p style="font-size: 14px;"><strong>Interest Rate:</strong> 12% p.a.</p>
                    <br>
                    <p style="font-size: 14px;"><strong>Next Steps</strong></p>
                    <ul style="font-size: 14px; line-height: 1.6;">
                        <li><strong>Review and Sign </strong>your Loan Sanction Letter and Agreement.</li>
                        <li><strong>Upload / Submit</strong> your signature specimen and any final documents (if not already provided).</li>
                        <li>Upon successful completion, your <strong>loan amount will be credited</strong> to your registered account.</li>
                        <li>Your EMI repayment schedule will commence from the following month, and monthly installments will be auto-debited from your account.</li>
                    </ul>
                    <br>
                    <br>
                    <ul style="font-size: 14px; line-height: 1.6;">
                        <li><strong>Loan Repayment –</strong> Your EMI payments will be auto-debited from your registered account (Account No. 7854 2231 5678 9102) starting from April 1, 2025. Please ensure sufficient balance to avoid penalties.</li>
                        <li><strong>Track Your Loan –</strong> Access your repayment schedule, statements, and loan details through BOK’s online portal or mobile app.</li>
                        <li><strong>Contact Us –</strong> For queries, please reach out at info@bok.net or call +880-XXX-XXXXXXX</li>
                    </ul>
                        <p style="font-size: 14px; line-height: 1.6;">
                        Thank you for choosing BOK. We look forward to serving your financial needs! 
                    </p>
                    <p style="font-size: 14px;"><strong>Best regards,</strong></p>
                    <p style="font-size: 14px;"><strong>BOK Personal Loan Team</strong></p>
                    <p style="font-size: 14px;">info@bok.net | +880-XXX-XXXXXXX</p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return email_body.strip()


def send_email_template_account_successful_personal_loan(email_address, **kwargs):
    logger.info("Sending Personal Loan approval email to customer ✅")
    msg = EmailMultiAlternatives(
        subject="Confirmation & Disbursement of Your Personal Loan – BOK",
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )

    html_content = account_opening_successful_email_template_personal_loan(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    # try:
    #     with open(pdf_path, "rb") as pdf_file:
    #         fileContent = pdf_file.read()
    #         msg.attach("Personal_Loan.pdf", fileContent, "application/pdf")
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
