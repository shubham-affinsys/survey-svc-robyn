def run():
    global slot_second_instance
    global slot_in_subscription_flow
    global otp_input
    global otp_input
    if "logout" in otp_input or "cancel cancel logout" in otp_input:
        otp_input_flag = "cancel logout"
    else:
        otp_input_flag = None
    
    slot_second_instance = None
    
    slot_in_subscription_flow = None
