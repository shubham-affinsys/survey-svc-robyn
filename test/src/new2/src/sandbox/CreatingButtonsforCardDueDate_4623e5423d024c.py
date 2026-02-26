def run():
    global slot_amt_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    slot_amt_choice = [
        {
            "title": "Stmt. Due: " + customize_amount(slot_user_card_dict[slot_user_card_choice]["outstanding_amt"]),
            "payload": slot_user_card_dict[slot_user_card_choice]["outstanding_amt"]
        },    
        {
            "title": "Min. Due: " + customize_amount(slot_user_card_dict[slot_user_card_choice]["minimum_amt"]),
            "payload": slot_user_card_dict[slot_user_card_choice]["minimum_amt"]
        },    
        {
            "title": "Go Back",
            "payload": "submenu"
        }
    ]
