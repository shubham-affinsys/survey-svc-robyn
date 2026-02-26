def run():
    global slot_abort
    global slot_abort
    global slot_joint_acc_flag
    global slot_dormant_acc_flag
    slot_abort = "no"
    
    if slot_joint_acc_flag == "J" or slot_dormant_acc_flag == "Y": 
        slot_abort = "yes"
