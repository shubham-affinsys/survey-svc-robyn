def run():
    global slot_re_input
    global user_acc_choice
    global slot_user_acc_list
    global slot_acc_num
    global slot_acc_type
    global slot_branch_id
    global slot_joint_acc_flag
    global slot_re_input
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    #print(f"User account choice ===> {user_acc_choice}")
    #print(f"User accounts ===> {slot_user_acc_list}")
    slot_re_input = "false"
    if user_acc_choice in slot_user_acc_list:
        slot_acc_num = slot_user_acc_dict[user_acc_choice]["acc_num"]
        slot_acc_type = slot_user_acc_dict[user_acc_choice]["acc_type"]
        slot_branch_id = slot_user_acc_dict[user_acc_choice]["branch_id"]
        slot_joint_acc_flag = slot_user_acc_dict[user_acc_choice]["joint_acc_flag"]
        #print("user_acc_choice",user_acc_choice)
        #slot_user_acc_dict.pop(user_acc_choice)
        #print(f"popped user selected account... {user_acc_choice}")
    else:
        #print("invalid choice.. re-ask user...")
        slot_re_input = "true"
    
    #print(f"Final Accounts ===> {slot_user_acc_dict}")
    #print(f"re-input ===> {slot_re_input}")
