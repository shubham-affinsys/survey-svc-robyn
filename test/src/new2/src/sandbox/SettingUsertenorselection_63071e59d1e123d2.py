def run():
    global slot_re_input
    global slot_tenor_selection
    global slot_user_tenor_list
    global slot_tenor_code
    global slot_max_amt
    global slot_profitrate
    global slot_acc_num
    global slot_re_input
    global slot_acc_num
    global slot_tenor_dict
    global slot_tenor_selection
    global slot_tenor_dict
    global slot_tenor_selection
    global slot_tenor_dict
    global slot_tenor_selection
    global slot_tenor_dict
    global slot_tenor_selection
    #print(f"User account choice ===> {user_acc_choice}")
    #print(f"User accounts ===> {slot_user_acc_list}")
    slot_re_input = "false"
    if slot_tenor_selection in slot_user_tenor_list:
        slot_tenor_code = slot_tenor_dict[slot_tenor_selection]["tenor_code"]
        slot_max_amt = slot_tenor_dict[slot_tenor_selection]["max_amt"]
        slot_profitrate = slot_tenor_dict[slot_tenor_selection]["profit_rate"]
        slot_acc_num = slot_tenor_dict[slot_tenor_selection]["acc_num"]
    else:
        #print("invalid choice.. re-ask user...")
        slot_re_input = "true"
        
    
    print("slot_acc_num ==>",slot_acc_num)
