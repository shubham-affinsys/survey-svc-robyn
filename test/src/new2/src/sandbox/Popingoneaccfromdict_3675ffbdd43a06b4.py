def run():
    global slot_acc_num
    global slot_acc_type
    global slot_branch_id
    global slot_user_acc_list
    global slot_user_acc_dict
    ss_temp_element = slot_user_acc_list.pop(0)
    temp=slot_user_acc_dict.pop(ss_temp_element)
    print("temp", temp)
    slot_acc_num = temp["acc_num"]
    slot_acc_type = temp["acc_type"]
    #print(temp[1]["acc_num"])
    slot_branch_id = temp["branch_id"]
    # print(temp[1]["branch_id"])
    
