def run():
    global slot_reinput
    global user_card_choice
    global slot_user_card_dict
    global slot_card_num
    global slot_picsum_product_type
    global slot_expiry_date
    global slot_reinput
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    slot_reinput = "no"
    #print(f"User chosen input for card selection ====> {user_card_choice}")
    if user_card_choice in slot_user_card_dict:
        slot_card_num = slot_user_card_dict[user_card_choice]["card_num"]
        slot_picsum_product_type = slot_user_card_dict[user_card_choice]["product_type"]
        slot_expiry_date = slot_user_card_dict[user_card_choice]["expiry_date"]
        # slot_available_cash_limit = lot_user_card_dict[user_card_choice]["available_cashlimit"]
        #slot_user_card_dict.pop(user_card_choice)
        #print("card number",slot_card_num)
        #print("slot_due_date",slot_due_date)
    else:
        #print("invalid input from user....")
        slot_reinput = "yes"
    #print(f"Slot Reinput ====> {slot_reinput}")
