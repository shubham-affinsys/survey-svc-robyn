def run():
    global slot_proceed
    global slot_user_acc_num
    global slot_user_acc_list
    global slot_acc_num
    global slot_acc_type
    global slot_branch_id
    global slot_joint_acc_flag
    global slot_dormant_acc_flag
    global slot_proceed
    global slot_user_acc_dict
    global slot_user_acc_num
    global slot_user_acc_dict
    global slot_user_acc_num
    global slot_user_acc_dict
    global slot_user_acc_num
    global slot_user_acc_dict
    global slot_user_acc_num
    global slot_user_acc_dict
    global slot_user_acc_num
    
    slot_proceed = "no"
    if slot_user_acc_num in slot_user_acc_list:
        slot_acc_num = slot_user_acc_dict[slot_user_acc_num]["acc_num"]
        slot_acc_type = slot_user_acc_dict[slot_user_acc_num]["acc_type"]
        slot_branch_id = slot_user_acc_dict[slot_user_acc_num]["branch_id"]
        slot_joint_acc_flag = slot_user_acc_dict[slot_user_acc_num]["joint_acc_flag"]
        slot_dormant_acc_flag = slot_user_acc_dict[slot_user_acc_num]["account_status"]
    else:
        #print("invalid choice.. re-ask user...")
        slot_proceed = "yes"
    
    #print(f"Final Accounts ===> {slot_user_acc_dict}")
    #print(f"re-input ===> {slot_re_input}")
