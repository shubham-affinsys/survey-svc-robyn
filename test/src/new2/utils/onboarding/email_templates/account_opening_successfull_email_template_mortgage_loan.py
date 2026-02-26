import os
import logging
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "bok_logo.png")
path = os.path.abspath(__file__)
pdf_path = os.path.join(os.path.dirname(path), "mortgage_loan.pdf")


def account_opening_successful_email_template_mortgage_loan(**kwargs):
    email_body = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mortgage Loan Approval & Disbursement</title>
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
                    <p style="font-size: 14px;"><strong>Dear Soerodiwirjo Soekhradjpersad,</strong></p>
                    <p style="font-size: 14px; line-height: 1.6;">
                        We are pleased to inform you that your Mortgage Loan has been successfully approved and disbursed. The loan amount has been credited to your designated account, and you can now proceed with your property purchase as planned.
                    </p>
                    <p style="font-size: 14px;"><strong>Loan Details</strong></p>
                    <p style="font-size: 14px;"><strong>Loan Account Number:</strong> 4598 2376 1123 7854</p>
                    <p style="font-size: 14px;"><strong>Customer Name:</strong> Soerodiwirjo Soekhradjpersad</p>
                    <p style="font-size: 14px;"><strong>Loan Amount:</strong> $250,000</p>
                    <p style="font-size: 14px;"><strong>Disbursement Date:</strong> March 13, 2025</p>
                    <p style="font-size: 14px;"><strong>Property Address:</strong> 1527 Maple Avenue, Los Angeles, CA 90012</p>
                    <p style="font-size: 14px;"><strong>Repayment Tenure:</strong> 20 years</p>
                    <p style="font-size: 14px;"><strong>Monthly EMI:</strong> $1,850</p>
                    <p style="font-size: 14px;"><strong>Interest Rate:</strong> 6.2% p.a.</p>
                    <p style="font-size: 14px;"><strong>Disbursed To:</strong> Soerodiwirjo Soekhradjpersad (Seller: Robert Mitchell)</p>
                    <br>
                    <p style="font-size: 14px;"><strong>Next Steps</strong></p>
                    <ul style="font-size: 14px; line-height: 1.6;">
                        <li><strong>Loan Repayment –</strong> Your EMI payments will be auto-debited from your registered account (Account No. 7854 2231 5678 9102) starting from April 1, 2025. Please ensure sufficient balance to avoid penalties.</li>
                        <li><strong>Complete Property Registration & Insurance –</strong> Kindly finalize the property registration and insurance as per loan agreement terms.</li>
                        <li><strong>Track Your Loan –</strong> You can access your loan details, repayment schedule, and statements through the BankBuddy mobile app or online portal at <a href="https://www.bankbuddy.ai">www.bankbuddy.ai</a>.</li>
                    </ul>
                    <br>
                    <p style="font-size: 14px; line-height: 1.6;">
                        For any queries, please contact our mortgage loan support team at <a href="mailto:mortgagesupport@bankbuddy.ai">mortgagesupport@bankbuddy.ai</a> or call <strong>+1-855-674-2201</strong>.
                    </p>
                    <p style="font-size: 14px; line-height: 1.6;">
                        Thank you for choosing BankBuddy for your mortgage financing. We look forward to supporting your homeownership journey!
                    </p>
                    <p style="font-size: 14px;"><strong>Best regards,</strong></p>
                    <p style="font-size: 14px;"><strong>BankBuddy Mortgage Loan Team</strong></p>
                    <p style="font-size: 14px;">mortgagesupport@bankbuddy.ai | +1-855-674-2201</p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return email_body.strip()


def send_email_template_account_successful_mortgage_loan(email_address, **kwargs):
    logger.info("Sending Mortgage Loan approval email to customer ✅")
    msg = EmailMultiAlternatives(
        subject="Confirmation & Disbursement of Your Mortgage Loan",
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )

    html_content = account_opening_successful_email_template_mortgage_loan(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(pdf_path, "rb") as pdf_file:
            fileContent = pdf_file.read()
            msg.attach("mortgage_loan.pdf", fileContent, "application/pdf")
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
