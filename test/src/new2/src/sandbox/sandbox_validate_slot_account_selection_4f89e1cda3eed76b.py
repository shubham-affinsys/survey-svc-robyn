def run():
    global slot_reinput
    global slot_account_selection
    global slot_account_selection
    global slot_rand_acc_mapping
    global slot_account_selection
    global slot_reinput
    global slot_user_selected_acc_num_liab
    global slot_account_selection
    global slot_rand_acc_mapping
    global slot_account_selection
    global slot_account_selection
    global slot_account_selection
    global slot_account_selection
    slot_reinput = "yes"
    print("!@#$",slot_account_selection)
    if slot_account_selection in slot_rand_acc_mapping:
        print("!@#$",slot_account_selection)
        slot_account_selection = slot_rand_acc_mapping[slot_account_selection]
        slot_reinput = "no"
        
        acc_type = ""
        if slot_account_selection.get("AccountClass").startswith("SA"):
            acc_type = "Savings"
    
        elif slot_account_selection.get("AccountClass").startswith("CA"):
            acc_type = "Current"
    
        acc_num = slot_account_selection.get("AccountIdentifier")
        acc_num = (
                        acc_num[:3]
                        + "-"
                        + acc_num[3:6]
                        + "-"
                        + acc_num[6:8]
                        + "XXXXX-"
                        + acc_num[-2:]
                    )
        slot_user_selected_acc_num_liab = acc_num
