def run():
    global slot_re_input
    global slot_tenor_selection
    global slot_tenor_list
    global slot_re_input
    global slot_tenor_selection
    #print(f"User account choice ===> {user_acc_choice}")
    #print(f"User accounts ===> {slot_user_acc_list}")
    slot_re_input = "false"
    if slot_tenor_selection in slot_tenor_list:
        print(f"chosen valid tenor.. {slot_tenor_selection}")
        pass
    else:
        #print("invalid choice.. re-ask user...")
        slot_re_input = "true"
