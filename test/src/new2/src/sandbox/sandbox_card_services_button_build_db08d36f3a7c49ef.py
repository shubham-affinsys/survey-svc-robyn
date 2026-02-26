def run():
    global slot_interactive_list_title
    global slot_btn_list
    global slot_etb_menu_btn_list
    global slot_btn_list
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = [
        # {
        #     "title": "Credit Card Available Balance",
        #     "payload": "card balance",
        #     "type":"payload"
        # },
        # {
        #     "title": "Last 5 Transactions",
        #     "payload": "card statement",
        #     "type":"payload"
        # },
        # {
        #     "title": "Card Payment",
        #     "payload": "card payment",
        #     "type":"payload"
        # },
        # {
        #     "title": "Easy Payment Plan",
        #     "payload": "easy payment plan",
        #     "type":"payload"
        # },
        # {
        #     "title": "Cash on Your Credit Cards",
        #     "payload": "Cash Card",
        #     "type":"payload"
        # },
        # {
        #     "title": "Card Block and Replacement",
        #     "payload": "block card",
        #     "type":"payload"
        # },
        {
            "title": "Card Replacement",
            "payload": "replacement card",
            "type":"payload"
        },
    
    ]
    slot_btn_list.extend(slot_etb_menu_btn_list)
    
