def run():
    global slot_cancel_check
    global slot_cancel_check
    global slot_in_subscription_flow
    global processed_message
    global slot_cancel_flag
    global slot_cancel_flag
    global slot_cancel_check
    global processed_message
    global slot_cancel_flag
    global slot_cancel_flag
    slot_cancel_check = None
    if slot_cancel_check:
        if "logout" in eval(slot_cancel_check):
            slot_cancel_flag = "logout"
        else:
            slot_cancel_flag = None
    else:
        if processed_message:
            if "logout" in processed_message:
                slot_cancel_flag = "logout"
            else:
                slot_cancel_flag = None
    
    slot_in_subscription_flow = None
