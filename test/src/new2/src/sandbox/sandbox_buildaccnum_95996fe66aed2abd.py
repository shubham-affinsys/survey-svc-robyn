def run():
    global slot_acc_num
    global slot_user_selected_acc_num_liab
    global slot_account_selection
    global slot_account_selection
    global slot_account_selection
    acc_type = ""
    if slot_account_selection.get("AccountClass").startswith("SA"):
        acc_type = "Savings"
    
    elif slot_account_selection.get("AccountClass").startswith("CA"):
        acc_type = "Current"
    
    slot_acc_num = acc_num = slot_account_selection.get("AccountIdentifier")
    slot_user_selected_acc_num_liab = acc_num = (
        acc_num[:3] + "-" + acc_num[3:6] + "-" + acc_num[6:8] + "XXXXX-" + acc_num[-2:]
    )
    
