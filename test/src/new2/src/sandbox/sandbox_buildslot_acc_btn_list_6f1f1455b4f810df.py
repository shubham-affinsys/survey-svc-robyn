def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_finance_btn_list
    slot_interactive_list_title = "Select an option"
    interactive_list_subtitle = ""    
    
    slot_finance_btn_list = [
        {
            "title": "1. Personal Finance",
            "description": "",
            "payload": "finance personal",
            "type": "payload",
        },
        {
            "title": "2. Home Finance",
            "description": "",
            "payload": "finance home",
            "type": "payload",
        },
        {
            "title": "3. Auto Finance",
            "description": "",
            "payload": "finance auto",
            "type": "payload",
        },
        {
            "title": "4. Business Finance",
            "description": "",
            "payload": "finance business",
            "type": "payload",
        },
    ]
