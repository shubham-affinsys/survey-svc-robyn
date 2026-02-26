def run():
    global user_card_choice
    global slot_invalid_choice
    global user_card_choice
    global slot_user_txn_dict
    global user_card_choice
    global user_card_choice
    global user_card_choice
    global user_card_choice
    global user_card_choice
    global slot_invalid_choice
    user_card_choice = user_card_choice.lower()
    slot_invalid_choice = "yes"
    import re
    user_input_list = re.split(r';|,|\.| ', user_card_choice)
    for i in user_input_list:
        for j in slot_user_txn_dict:
            if i==j.lower():
                slot_invalid_choice = "no"
                
    if ("sub-menu" in user_card_choice) or ("submenu" in user_card_choice) or ("sub menu" in user_card_choice):
        user_card_choice = "sub menu"
    
    
    
