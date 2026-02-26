def run():
    global slot_otp_message
    global slot_advance_required
    slot_otp_message = "for your Salary in Advance request of AED " + customize_amount(slot_advance_required) + " via DIB WhatsApp Banking. Valid for 5 mins only. Never share your OTP with anyone"
    #print("slot_otp_message ===> ", slot_otp_message)
