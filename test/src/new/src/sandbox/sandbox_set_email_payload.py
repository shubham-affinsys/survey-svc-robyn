def run():
    global slot_user_email
    global slot_email
    global slot_email_subject
    global slot_email_body
    global slot_image_file
    from datetime import datetime, timezone, timedelta
    
    dubai_tz = timezone(timedelta(hours=4))
    utc_time = datetime.now(timezone.utc)
    dubai_time = utc_time.astimezone(dubai_tz)
    formatted_dubai_time = dubai_time.strftime("%B %d, %Y %I:%M %p GST")
    
    slot_user_email=slot_email
    slot_email_subject = "Your Copy of SWIFT Message"
    slot_email_body =   f'''Dear Customer,
    Please find below a Copy of SWIFT Message as of {formatted_dubai_time}:
    (See image below for full details)
    
    If you have any questions or need assistance, our support team is here to help.
    
    Thank you for choosing Marsheq.
    
    Warm regards,
    Marsheq Team
    Customer Support: corporate-csu@mashreq.com | +97144244444'''
    slot_image_file = "https://beta1.studio.bankbuddy.me/images/mashreq.pdf"
