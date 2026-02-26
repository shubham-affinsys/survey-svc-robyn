def run():
    global slot_iban_num
    global slot_logo
    global slot_iban_num
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_AccountNo
    #slot_iban_num = "AE800240005520879581902"
    slot_iban_num = slot_user_acc_dict[slot_AccountNo]["iban_acc_num"]
    print("slot_iban_num--->",slot_iban_num)
    print("slot_user_acc_dict---->",slot_user_acc_dict)
    
    
    
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_declined_new.png"
    
    
    
    
