def run():
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_lead_product_type_list
    global slot_lead_product_category
    global slot_lead_product_category
    type_btn_list_mapping = {
        "cards": [
            {
                "title": "The Emirates Skywards",
                "description": "",
                "payload": "the_emirates_skywards",
                "type": "payload",
            },
            {
                "title": "Consumer Cashback",
                "description": "",
                "payload": "consumer_cashback",
                "type": "payload",
            },
            {"title": "Prime ", "description": "", "payload": "prime ", "type": "payload"},
            {
                "title": "Al Islami ",
                "description": "",
                "payload": "al_islami ",
                "type": "payload",
            },
        ],
        "finance": [
            {
                "title": "Personal Finance",
                "description": "",
                "payload": "personal_finance",
                "type": "payload",
            },
            {
                "title": "Auto Finance",
                "description": "",
                "payload": "auto_finance",
                "type": "payload",
            },
            {
                "title": "Home Finance",
                "description": "",
                "payload": "home_finance",
                "type": "payload",
            },
        ],
        "accounts": [
            {
                "title": "XTRA Salary Transfer Acc",
                "description": "",
                "payload": "~xtra_salary_transfer_acc",
                "type": "payload",
            },
            {
                "title": "Current Account",
                "description": "",
                "payload": "current_account",
                "type": "payload",
            },
            {
                "title": "2 in 1 Account",
                "description": "",
                "payload": "2_in_1_account",
                "type": "payload",
            },
            {
                "title": "Savings Account",
                "description": "",
                "payload": "savings_account",
                "type": "payload",
            },
            {"title": "Other", "description": "", "payload": "other", "type": "payload"},
        ],
    }
    interactive_list_subtitle = ""
    
    slot_interactive_list_title = slot_lead_product_category.title()
    
    slot_lead_product_type_list = type_btn_list_mapping.get(slot_lead_product_category)
    
