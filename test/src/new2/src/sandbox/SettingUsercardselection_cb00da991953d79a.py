def run():
    global slot_reinput
    global user_card_choice
    global slot_user_card_dict
    global slot_card_num
    global slot_picsum_product_type
    global slot_due_date
    global slot_ShadowAccountNumber
    global slot_reinput
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    slot_reinput = "no"
    #print(f"User chosen input for card selection ====> {user_card_choice}")
    if user_card_choice in slot_user_card_dict:
        slot_card_num = slot_user_card_dict[user_card_choice]["card_num"]
        slot_picsum_product_type = slot_user_card_dict[user_card_choice]["product_type"]
        slot_due_date = slot_user_card_dict[user_card_choice]["due_date"]  
        slot_ShadowAccountNumber = slot_user_card_dict[user_card_choice]["ShadowAccountNumber"]
        slot_user_card_dict.pop(user_card_choice)
        #print("card number",slot_card_num)
        #print("slot_due_date",slot_due_date)
    else:
        #print("invalid input from user....")
        slot_reinput = "yes"
    #print(f"Slot Reinput ====> {slot_reinput}")
