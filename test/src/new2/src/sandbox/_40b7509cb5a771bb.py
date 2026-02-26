def run():
    global slot_otp_reask
    global slot_user_entered_otp
    global slot_otp_reask
    slot_otp_reask = "yes"
    
    if slot_user_entered_otp == "123456":
        slot_otp_reask = "no"
