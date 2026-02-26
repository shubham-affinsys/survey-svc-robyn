def run():
    global slot_abort
    global slot_user_input
    global slot_abort
    global slot_abort
    global slot_abort
    try:
        user_input_as_int = int(slot_user_input)
        if 0 <= user_input_as_int <= int(ENV_AFF_MAX_SCHOOL_CHILD):
            slot_abort = "no"
        else:
            slot_abort = "yes"
    except ValueError:
        slot_abort = "yes"
    
    print(slot_abort)
    
    
    #feb8-
