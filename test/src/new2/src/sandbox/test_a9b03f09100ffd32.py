def run():
    global slot_nearest_atms
    global slot_btn_list
    global slot_interactive_list_title
    global slot_btn_list
    
    slot_nearest_atms = ""
    
    slot_btn_list = []
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = [
        {
            "title": "QR 1",
            "payload": "qr1",
            "type":"payload"
        },{
            "title": "QR 2",
            "payload": "qr2",
            "type":"payload"
        },{
            "title": "QR 3",
            "payload": "qr3",
            "type":"payload"
        },
        {
            "title": "Account🏦",
            "description":"",
            "payload": "account",
            "type":"payload"
        },
        {
            "title": "FAQs❓",
            "description":"",
            "payload": "faq",
            "type":"payload"
        },
        {
            "title": "DIB Branches",
            "description":"",
            "payload": "atms",
            "type":"payload"
        },
        {
            "title": "Settings⚙️",
            "description":"",
            "payload": "settings",
            "type":"payload"
        },
        
    ]
    
