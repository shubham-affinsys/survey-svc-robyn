def run():
    global slot_merchant_name
    global slot_txn_date
    global slot_txn_amt
    global slot_txn_ref_num
    global slot_card_num
    global slot_user_txn_dict
    #temp=slot_user_acc_dict.popitem()
    temp = slot_user_txn_dict.popitem()
    #print("temp", temp)
    
    slot_merchant_name = temp[1]["merchant_name"]
    slot_txn_date = temp[1]["due_date"]
    slot_txn_amt = temp[1]["balance"]
    slot_txn_ref_num = temp[1]["transaction_ref"]
    slot_card_num = temp[1]["card_num"]
    
    
    
