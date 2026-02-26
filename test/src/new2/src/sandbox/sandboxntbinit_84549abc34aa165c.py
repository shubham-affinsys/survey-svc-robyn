def run():
    global slot_btn_list
    global slot_ntb_menu_btn_list
    
    slot_btn_list = slot_ntb_menu_btn_list +[
        {
            "title": "Liability Letter Requests (Excluding Home Finance)",
            "payload": "liablity letter",
            "type": "payload",
        },
        {
            "title": "No Liability Letter Requests",
            "payload": "no liablity letter",
            "type": "payload",
        },
        {
            "title": "Personal Finance settlement",
            "payload": "finance personal early settlement",
            "type": "payload",
        },
        {
            "title": "Auto Finance Settlement",
            "payload": "finance auto early settlement",
            "type": "payload",
        },
        {"title": "Request Status", "payload": "service request status", "type": "payload"},
    ]
