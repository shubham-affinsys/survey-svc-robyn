def run():
    global slot_loop_end
    global slot_acc_num
    global slot_branch_id
    global slot_user_accounts_fstl
    global slot_loop_end
    global slot_acc_iterator
    slot_loop_end = "no"
    try:
        account = slot_user_accounts_fstl[slot_acc_iterator.pop(0)]
        
        slot_acc_num =  account.get("AccountIdentifier")
        slot_branch_id = account.get("BranchIdentifier")
    
    except IndexError as e:
        slot_loop_end = "yes"
