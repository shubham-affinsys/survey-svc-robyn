def run():
    global slot_second_instance
    global slot_in_subscription_flow
    global slot_user_input_flag
    global slot_user_input_flag
    global slot_user_input_no
    global slot_user_input_no
    if "logout" in slot_user_input_no or "cancel cancel logout" in slot_user_input_no:
        slot_user_input_flag = "cancel logout"
    else:
        slot_user_input_flag = None
    
    slot_second_instance = None
    slot_in_subscription_flow = None
    
    
