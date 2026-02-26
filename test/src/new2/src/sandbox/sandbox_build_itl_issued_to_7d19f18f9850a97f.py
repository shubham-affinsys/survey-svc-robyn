def run():
    global slot_issued_to_btn_list
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_user_has_only_home_finance
    global slot_user_has_only_home_finance
    global slot_user_has_credit_card
    global slot_user_has_personal_finance
    global slot_user_has_auto_finance
    global slot_user_has_home_finance
    slot_issued_to_btn_list = [
        {
            "title": "Non-Financials Sector",
            "description": "Dewan, Insurance,... etc",
            "payload": "non_financial_institutions",
            "type": "payload",
        },
        {
            "title": "Financial Sector",
            "description": "Banking , Financi... etc",
            "payload": "financial_institutions",
            "type": "payload",
        },
    ]
    interactive_list_subtitle = ""
    
    slot_interactive_list_title = "Issued to"
    
    
    
    slot_user_has_only_home_finance = "no"
    
    
    if all(
        [
            slot_user_has_credit_card == "no",
            slot_user_has_personal_finance == "no",
            slot_user_has_auto_finance == "no",
            slot_user_has_home_finance == "yes",
        ]
    ):
        slot_user_has_only_home_finance = "yes"
