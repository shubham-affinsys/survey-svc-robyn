def run():
    global slot_reason_for_settlement_btn_list
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_reason_for_loan
    global slot_reason_for_loan
    global slot_reason_for_settlement
    btn_mapping = {
        "change_in_status": [
            {
                "title": "Changing Job",
                "description": "",
                "payload": "changing_job",
                "type": "payload",
            },
            {
                "title": "Leaving Country",
                "description": "",
                "payload": "leaving_country",
                "type": "payload",
            },
            {
                "title": "Retired",
                "description": "",
                "payload": "retired",
                "type": "payload",
            },
        ],
        "extra_cash": [
            {"title": "Bonus ", "description": "", "payload": "bonus ", "type": "payload"},
            {
                "title": "Savings",
                "description": "",
                "payload": "savings",
                "type": "payload",
            },
            {
                "title": "Settling for New Finance",
                "description": "",
                "payload": "settling_for_new_finance",
                "type": "payload",
            },
            
        ],
    }
    
    slot_reason_for_settlement_btn_list = btn_mapping.get(slot_reason_for_loan)
    slot_interactive_list_title = "Select a Reason"
    interactive_list_subtitle = ""
    
    if slot_reason_for_loan == "other":
        slot_reason_for_settlement = ""
    
    
    
    
