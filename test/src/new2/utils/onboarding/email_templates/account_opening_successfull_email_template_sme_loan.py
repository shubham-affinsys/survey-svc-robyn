import os
import logging
from django.conf import settings
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(__file__)
IMAGE_PATH = os.path.join(BASE_DIR, "mdb_logo.png")
path = os.path.abspath(__file__)
pdf_path = os.path.join(os.path.dirname(path), "StartUp_Loan.pdf")


def account_opening_successful_email_template_sme_loan(**kwargs):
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
                    <p style="font-size: 14px;"><strong>Dear Tafi Sheikh,</strong></p>
                    <p style="font-size: 14px; line-height: 1.6;">
                        We are delighted to inform you that your MDB Start-up Loan has been successfully approved and disbursed. The loan proceeds have been credited to your designated Midland Bank account to support your entrepreneurial journey.
                    </p>
                    <p style="font-size: 14px;"><strong>Loan Details</strong></p>
                    <p style="font-size: 14px;"><strong>Loan Account Number:</strong> 1287 5643 9021</p>
                    <p style="font-size: 14px;"><strong>Customer Name:</strong> TAFI SHEIKH</p>
                    <p style="font-size: 14px;"><strong>Loan Amount:</strong> AED 2,000,000</p>
                    <p style="font-size: 14px;"><strong>Disbursement Date:</strong> October 05, 2025</p>
                    <p style="font-size: 14px;"><strong>Repayment Tenure:</strong> 36 Months</p>
                    <p style="font-size: 14px;"><strong>Grace Period:</strong> 4 Months</p>
                    <p style="font-size: 14px;"><strong>Monthly EMI:</strong> AED 50,000</p>
                    <p style="font-size: 14px;"><strong>Interest Rate:</strong> 4.00% p.a.</p>
                    <p style="font-size: 14px;"><strong>Disbursed To:</strong> SHEIKH MANUFACTURING & CO. (PROPRIETORSHIP)</p>
                    <p style="font-size: 14px;"><strong>Business Sector:</strong> MANUFACTURING</p>
                    <br>
                    <p style="font-size: 14px;"><strong>Next Steps</strong></p>
                    <ul style="font-size: 14px; line-height: 1.6;">
                      <li><strong>Loan Repayment –</strong> Your EMI payments will be auto-debited from your registered MDB account (Account No. 0134-985632) as per the repayment schedule. Please ensure sufficient balance for timely processing.</li>
                      <li><strong>Business Execution –</strong> Kindly utilize the loan amount strictly for the approved purpose (project financing/fixed assets purchase) in accordance with your loan agreement.</li>
                      <li><strong>Track Loan Status –</strong> You may view your loan details, repayment schedule, and account statements via the MDB NetBanking portal or by visiting any MDB branch.</li>
                    </ul>
                    <br>
                    <p>You will also receive an official PDF copy of your loan sanction details, including:</p>
                    <ul style="font-size: 14px; line-height: 1.6;">
                      <li><strong>Support –</strong> Our SME Relationship Officers will remain in touch to monitor your business progress and provide guidance when needed.</li>
                      <li><strong>Queries –</strong> For any questions regarding your loan, please contact us at 📧 sme@midlandbankbd.com | ☎️ +880-9612-633633.</li>
                      <li><strong>Appreciation –</strong> Thank you for choosing Midland Bank as your trusted partner in entrepreneurship. We wish you every success in your business journey.</li>
                    </ul>

                    <p style="font-size: 14px;"><strong>Best regards,</strong></p>
                    <p style="font-size: 14px;"><strong>MDB SME Loan Support Team</strong></p>
                    <p style="font-size: 14px;">sme@midlandbankbd.net | +880-9612-633633</p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return email_body.strip()


def send_email_template_account_successful_sme_loan(email_address, **kwargs):
    logger.info("Sending Personal Loan approval email to customer ✅")
    msg = EmailMultiAlternatives(
        subject="Confirmation & Disbursement of Your MDB Start-up Loan",
        from_email=settings.EMAIL_HOST_USER,
        to=[email_address],
    )

    html_content = account_opening_successful_email_template_sme_loan(**kwargs)
    msg.attach_alternative(html_content, "text/html")
    try:
        with open(pdf_path, "rb") as pdf_file:
            fileContent = pdf_file.read()
            msg.attach("StartUp_Loan.pdf", fileContent, "application/pdf")
    except Exception as e:
        logger.error("Error attaching PDF: %s", e)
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
