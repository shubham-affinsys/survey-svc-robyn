def run():
    global slot_re_input
    global user_acc_choice
    global slot_user_acc_list
    global slot_acc_num
    global slot_acc_type
    global slot_branch_id
    global slot_user_acc_list
    global slot_re_input
    global user_acc_choice
    global slot_user_acc_list
    global slot_user_acc_dict
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_dict
    #print(f"User account choice ===> {user_acc_choice}")
    #print(f"User accounts ===> {slot_user_acc_list}")
    slot_re_input = "false"
    if user_acc_choice in slot_user_acc_list:
        slot_acc_num = slot_user_acc_dict[user_acc_choice]["acc_num"]
        slot_acc_type = slot_user_acc_dict[user_acc_choice]["acc_type"]
        slot_branch_id = slot_user_acc_dict[user_acc_choice]["branch_id"]
        #print("user_acc_choice",user_acc_choice)
        temp_index = slot_user_acc_list.index(user_acc_choice)
        slot_user_acc_list = slot_user_acc_list[temp_index:] + slot_user_acc_list[:temp_index]
        tt = slot_user_acc_list.pop(0)
        print("popped from list.... ", tt)
        print("slot_user_acc_list --- ", slot_user_acc_list)
        slot_user_acc_dict.pop(tt)
        print("new dict.... ", slot_user_acc_dict)
        #print(f"popped user selected account... {user_acc_choice}")
    else:
        #print("invalid choice.. re-ask user...")
        slot_re_input = "true"
    
    #print(f"Final Accounts ===> {slot_user_acc_dict}")
    #print(f"re-input ===> {slot_re_input}")
