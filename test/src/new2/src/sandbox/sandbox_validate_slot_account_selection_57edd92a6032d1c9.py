def run():
    global slot_reinput
    global slot_account_selection
    global slot_rand_acc_mapping
    global slot_account_selection
    global slot_reinput
    global slot_rand_acc_mapping
    global slot_account_selection
    slot_reinput = "yes"
    
    if slot_account_selection in slot_rand_acc_mapping:
        slot_account_selection = slot_rand_acc_mapping[slot_account_selection]
        slot_reinput = "no"
