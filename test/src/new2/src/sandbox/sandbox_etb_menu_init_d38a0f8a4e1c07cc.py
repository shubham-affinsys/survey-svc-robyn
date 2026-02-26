def run():
    global slot_btn_list
    global slot_etb_menu_btn_list
    slot_btn_list = slot_etb_menu_btn_list +[
        {
            "title": "Liability Letter Request (Personal / Auto Finance & Credit Cards)",
            "payload": "liablity letter",
            "type": "payload",
        },
        {
            "title": "No Liability Letter Request",
            "payload": "no liablity letter",
            "type": "payload",
        },
        {
            "title": "Personal Finance Settlement",
            "payload": "finance personal early settlement",
            "type": "payload",
        },
        {
            "title": "Auto Finance Settlement",
            "payload": "finance auto early settlement",
            "type": "payload",
        },
        {
            "title": "IBAN Letter Request",
            "payload": "iban letter",
            "type": "payload",
        },
        {
            "title": "ATM/CDM Dispute",
            "payload": "atm dispute",
            "type": "payload",
        },
        {
            "title": "Balance Certificate Request",
            "payload": "balance certificate letter",
            "type": "payload",
        },
        {
            "title": "Account Confirmation Letter",
            "payload": "account confimration letter",
            "type": "payload",
        },
        # {
        #     "title": "Card Transactions Early Settlement",
        #     "payload": "pdifour",
        #     "type": "payload",
        # },
        {"title": "Request Status", "payload": "service request status", "type": "payload"},
        {"title": "Installment Deferment", "payload": "deferment", "type": "payload"},
    ]
