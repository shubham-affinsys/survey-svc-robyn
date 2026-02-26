def run():
    global slot_acc_num
    global slot_acc_type
    global slot_branch_id
    global slot_user_acc_dict
    temp=slot_user_acc_dict.popitem()
    #print("temp", temp)
    slot_acc_num = temp[1]["acc_num"]
    slot_acc_type = temp[1]["acc_type"]
    #print(temp[1]["acc_num"])
    slot_branch_id = temp[1]["branch_id"]
    #print(temp[1]["branch_id"])
