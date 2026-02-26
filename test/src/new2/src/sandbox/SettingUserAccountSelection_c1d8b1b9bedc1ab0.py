def run():
    global slot_acc_num
    global slot_branch_id
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    choice = list(slot_user_acc_dict.keys())[0]
    slot_acc_num = slot_user_acc_dict[choice]["acc_num"]
    slot_branch_id = slot_user_acc_dict[choice]["branch_id"]
    
    # print("slot_acc_num",slot_acc_num)
    # print("slot_branch_id",slot_branch_id)
