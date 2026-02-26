def run():
    global slot_btn_list
    global slot_interactive_list_title
    global slot_btn_list
    global slot_btn_list
    global slot_btn_list
    global slot_etb_menu_btn_list
    slot_btn_list = []
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = [
        {
            "title": "Account Balance",
            "payload": "account balance",
            "type": "payload",
        },
        {
            "title": "Last 5 Transactions",
            "payload": "account statement",
            "type": "payload",
        },
        {
            "title": "Last Salary Credit Date & Amount",
            "payload": "last salary credit date",
            "type": "payload",
        },
    
        {
            "title": "Debit Card Block & Replacement",
            "payload": "card block",
            "type": "payload",
        },
        {
            "title": "IPO Subscription",
            "payload": "ipo",
            "type": "payload",
        },
    ]
    
    
    slot_btn_list = slot_btn_list + slot_etb_menu_btn_list
    
    
    
    
    
    
