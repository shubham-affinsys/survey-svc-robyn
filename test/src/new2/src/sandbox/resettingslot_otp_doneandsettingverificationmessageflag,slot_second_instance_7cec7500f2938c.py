def run():
    global slot_otp_done
    global slot_verification_confirmtext
    global slot_second_instance
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    slot_otp_done = None
    slot_verification_confirmtext = "yes"
    slot_second_instance ="yes"
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
