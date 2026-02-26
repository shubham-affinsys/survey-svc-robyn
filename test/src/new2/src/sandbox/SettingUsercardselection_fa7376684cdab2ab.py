def run():
    global slot_reinput
    global user_card_choice
    global slot_user_txn_dict
    global slot_merchant_name
    global slot_txn_date
    global slot_txn_date
    global slot_txn_amt
    global slot_txn_ref_num
    global slot_card_num
    global slot_reinput
    global slot_txn_date
    global slot_user_txn_dict
    global user_card_choice
    global slot_user_txn_dict
    global user_card_choice
    global slot_user_txn_dict
    global user_card_choice
    global slot_user_txn_dict
    global user_card_choice
    global slot_user_txn_dict
    global user_card_choice
    from datetime import datetime
    
    def change_date_format(input_date):
        # Parse the input date string
        parsed_date = datetime.strptime(input_date, '%Y/%m/%d')
    
        # Format the date to DD/MM/YYYY
        formatted_date = parsed_date.strftime('%d/%m/%Y')
    
        return formatted_date
    
    slot_reinput = "no"
    #print(f"User chosen input for card selection ====> {user_card_choice}")
    if user_card_choice in slot_user_txn_dict:
        slot_merchant_name = slot_user_txn_dict[user_card_choice]["merchant_name"]
        slot_txn_date = slot_user_txn_dict[user_card_choice]["due_date"]
        slot_txn_date = change_date_format(slot_txn_date)
        slot_txn_amt = slot_user_txn_dict[user_card_choice]["balance"]
        slot_txn_ref_num = slot_user_txn_dict[user_card_choice]["transaction_ref"]
        slot_card_num = slot_user_txn_dict[user_card_choice]["card_num"]
        #slot_card_num = slot_user_txn_dict[user_card_choice]["card_num"]
        #slot_picsum_product_type = slot_user_card_dict[user_card_choice]["product_type"]
        #slot_shadow_acc_num = slot_user_card_dict[user_card_choice]["shadow_acc"]
    
    else:
        #print("invalid input from user....")
        slot_reinput = "yes"
    #print(f"Slot Reinput ====> {slot_reinput}")
