def run():
    global slot_cancel_check
    global slot_cancel_check
    global slot_in_subscription_flow
    global slot_ENV_USE_DLS_CANCEL
    global interactive_list_subtitle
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
    
    
    slot_ENV_USE_DLS_CANCEL = get_env_or_default("ENV_USE_DLS_CANCEL","yes")
    
    interactive_list_subtitle = "All Banking Services"
