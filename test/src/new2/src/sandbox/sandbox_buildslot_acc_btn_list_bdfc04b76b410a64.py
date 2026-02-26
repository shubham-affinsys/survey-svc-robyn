def run():
    global slot_interactive_list_title
    global slot_acc_btn_list
    global interactive_list_subtitle
    slot_interactive_list_title = "Select an option"
    slot_acc_btn_list = [
        {
            "title": "1. Current Account",
            "description": "",
            "payload": "current account",
            "type": "payload",
        },
        {
            "title": "2. Savings Account",
            "description": "",
            "payload": "saving account",
            "type": "payload",
        },
        {
            "title": "3. Joint Account",
            "description": "",
            "payload": "Account Alislami Joint",
            "type": "payload",
        },
        {
            "title": "4. Deposits",
            "description": "",
            "payload": "Deposit",
            "type": "payload",
        },{
            "title": "5. Business Account",
            "description": "",
            "payload": "Account Business",
            "type": "payload",
    },]
    
    interactive_list_subtitle = ""
