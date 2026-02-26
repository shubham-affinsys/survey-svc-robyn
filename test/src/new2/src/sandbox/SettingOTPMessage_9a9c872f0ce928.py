def run():
    global slot_otp_message
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    slot_otp_message = "to unsubscribe for DIB WhatsApp Banking. Valid for 5 mins only. Never share your OTP with anyone"
    # print("slot_otp_message ===> ", slot_otp_message)
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
        
    print("==========> ", slot_rmn)
