from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
# from core.api.message.dispatcher.utils import Dispatcher
from django.core.cache import cache
from django.http import HttpResponse
from rest_framework.exceptions import APIException
from rest_framework.exceptions import ValidationError
from core.utils.process_api import ApiFulfilment
# from core.utils.misc import get_channel_object
from channels_interface.controllers.utils import get_channel_object
from channels_interface.controllers.dispatcher import Dispatcher
import logging,json
import asyncio

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import csv
import io



def callback(request, **kwargs):
    email_data= {
    "sarah@gmail.com": {
        "Request for Account Statement": "Customer: I need my account statement for the past 6 months. Please provide it. Agent: Your statement has been attached. Please enter your customer ID to open the pdf. Let us know if you need further assistance. Customer Thank you!",
        "Credit Card Limit Increase Request":"Customer: I would like to request an increase in my credit card limit. Agent. Please provide your latest income proof for verification. Customer I have attached my latest salary slip. Agent Your request has been approved, and your new Fimit is $10,000.",
        "Unauthorized Transaction Report":"Customer: I noticed an unauthorized transaction of $150 on my account. Please investigate. Agent. We have raised a dispute for this transaction. The resolution may take 5-7 business days. Customer. Thank you. Please keep me updated.",
        "Loan Payment Due Date Confirmation":"Customer. Can you confirm my upcoming loan payment due date? Agent. Your next loan payment of $500 is due on March 10th. Customer. Thank you!",
        "Internet Banking Password Reset Assistance":"""Customer:
Dear Support Team,
I seem to have forgotten my internet banking password and am unable to log in. Could you please guide me on how to reset it?
Thank you,
Majed
Agent:
Dear Majed,
Thank you for reaching out to us. I understand that you’re having trouble accessing your internet banking account.
To reset your password, please follow these steps:
Visit our website and click on the 'Forgot Password' link.
Enter your registered email address and follow the prompts.
You will receive a password reset link in your email.
Would you like me to send you the reset link directly? Please let me know.
Best regards,
Sarah
Customer Support Team
Customer:
Hi Sarah,
Yes, please send me the reset link.
Thanks,
Majed
Agent:
Dear Majed,
I have sent the password reset link to your registered email address. Please check your inbox, including the spam/junk folder. Let me know if you need further assistance.
Best regards,
Sarah
Customer Support Team
Customer:
Hi Sarah,
I received the link and have successfully reset my password. Thanks for your prompt help!
Best,
Majed"""
    },
    "majed@gmail.com": {
        "Request for Account Statement": "Customer: I need my account statement for the past 6 months. Please provide it. Agent: Your statement has been attached. Please enter your customer ID to open the pdf. Let us know if you need further assistance. Customer Thank you!",
    },
    "dalia@gmail.com": {
        "Unauthorized Transaction Report":"Customer: I noticed an unauthorized transaction of $150 on my account. Please investigate. Agent. We have raised a dispute for this transaction. The resolution may take 5-7 business days. Customer. Thank you. Please keep me updated.",
        "Loan Payment Due Date Confirmation":"Customer. Can you confirm my upcoming loan payment due date? Agent. Your next loan payment of $500 is due on March 10th. Customer. Thank you!",
        "Internet Banking Password Reset Assistance":"Customer I forgot my internet banking password. How can I reset it? Agent: You can reset it using the 'Forgot Password option on our website. Would you like me to send you a reset link? Customer. Yes, please. Agent: A password reset link has been sent to your registered email. Customer: I have reset my password. Thanks for the help! "
    },
    "mark@yahoo.com": {
        "Request for Account Statement": """"Customer:
Hi,

Can you please send me the account statement for the last three months? I need it urgently for my records.
Thanks,

Bilad
Agent:

Bilad,

You should just download it from the website. It’s not that hard. I can’t keep sending statements to everyone who asks. Figure it out yourself.
 
Mark

Customer Support
Customer:
Hi Mark,

I tried downloading it, but I’m having trouble accessing my account. Can you please help me with the statement?
Thanks,

Bilad
Agent:
Look,

I already told you to use the website. If you can’t do it, contact tech support. I can’t deal with this right now.
 
Mark
Customer:
Hi,

This is really frustrating. I just need my statement. Can you at least guide me on what to do?
 
Bilad
Agent:
Fine,

Go to the website, click on "Statements," log in, and download it. That’s it. I don’t have time for this.
 
Mark
 """,
        "Credit Card Limit Increase Request":"Customer: I would like to request an increase in my credit card limit. Agent. Please provide your latest income proof for verification. Customer I have attached my latest salary slip. Agent Your request has been approved, and your new Fimit is $10,000.",
        "Unauthorized Transaction Report":"Customer: I noticed an unauthorized transaction of $150 on my account. Please investigate. Agent. We have raised a dispute for this transaction. The resolution may take 5-7 business days. Customer. Thank you. Please keep me updated."
    },
    "safa@yahoo.com": {
        "Request for Account Statement": "Customer: I need my account statement for the past 6 months. Please provide it. Agent: Your statement has been attached. Please enter your customer ID to open the pdf. Let us know if you need further assistance. Customer Thank you!",
        "Loan Payment Due Date Confirmation":"Customer. Can you confirm my upcoming loan payment due date? Agent. Your next loan payment of $500 is due on March 10th. Customer. Thank you!",
        "Internet Banking Password Reset Assistance":"Customer I forgot my internet banking password. How can I reset it? Agent: You can reset it using the 'Forgot Password option on our website. Would you like me to send you a reset link? Customer. Yes, please. Agent: A password reset link has been sent to your registered email. Customer: I have reset my password. Thanks for the help! "
    }
    }
    email = request.query_params.get('email')
    if not email:
        return Response(data={"error":"Email is required field"},status=404)
    
    email_subs =[
        {
            "sub":sub,
            "desc":desc
        }   
        for sub,desc in email_data.get(email).items()
    ]
    
    return Response(data={"subjects":email_subs},status=201)