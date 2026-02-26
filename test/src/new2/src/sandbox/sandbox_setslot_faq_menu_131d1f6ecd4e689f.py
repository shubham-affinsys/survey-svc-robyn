def run():
    global slot_faq_menu
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_btn_faq_list
    slot_faq_menu = "yes"
    interactive_list_subtitle = ""
    slot_interactive_list_title = "FAQs"
    slot_btn_faq_list = [
        {
            "title": "1. Accounts",
            "description":"",
            "payload": "account",
            "type":"payload"
        },
        {
            "title": "2. Cards",
            "description":"",
            "payload": "cards",
            "type":"payload"
        },
        {
            "title": "3. Finance",
            "description":"",
            "payload": "finance",
            "type":"payload"
        },
        {
            "title": "4. Other Services",
            "description":"",
            "payload": "service",
            "type":"payload"
        },
    ]
    
