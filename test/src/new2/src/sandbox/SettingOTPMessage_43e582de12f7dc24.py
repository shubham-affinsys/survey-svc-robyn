def run():
    global slot_otp_done
    global slot_second_instance
    global slot_otp_message
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    slot_otp_done = None
    slot_second_instance ="yes"
    
    slot_otp_message = f"is your OTP to replace your card via DIB alt on WhatsApp. Valid for 5 mins only. Never share your OTP with anyone."
    #print("slot_otp_message ===> ", slot_otp_message)
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
