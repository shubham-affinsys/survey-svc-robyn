def run():
    global slot_re_input
    global user_acc_choice
    global slot_user_tenor_dict
    global slot_tenor_code
    global slot_tenor_desc
    global slot_re_input
    global slot_user_tenor_dict
    global user_acc_choice
    global slot_user_tenor_dict
    global user_acc_choice
    #print(f"User account choice ===> {user_acc_choice}")
    #print(f"User accounts ===> {slot_user_acc_list}")
    
    slot_re_input = "false"
    if user_acc_choice in slot_user_tenor_dict:
        slot_tenor_code = slot_user_tenor_dict[user_acc_choice]["tenor_code"]
        slot_tenor_desc = slot_user_tenor_dict[user_acc_choice]["tenor_desc"]
       
        #print(f"popped user selected account... {user_acc_choice}")
    else:
        #print("invalid choice.. re-ask user...")
        slot_re_input = "true"
    
    #print(f"Final Accounts ===> {slot_user_acc_dict}")
    #print(f"re-input ===> {slot_re_input}")
