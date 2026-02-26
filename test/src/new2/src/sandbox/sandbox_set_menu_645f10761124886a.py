def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn_list
    
    slot_interactive_list_title = "Dispute Type";
    interactive_list_subtitle = "";
    
    slot_btn_list = [
      {
        "title": "Cash Withdrawal",
        "description": "",
        "payload": "cash_withdrawal",
        "type": "payload",
      },
      {
        "title": "Cash Deposit",
        "description": "",
        "payload": "cash_deposit",
        "type": "payload",
      },
      {
        "title": "Cheque Deposit",
        "description": "",
        "payload": "cheque_deposit",
        "type": "payload",
      },
      {
        "title": "Card Payment",
        "description": "",
        "payload": "card_payment",
        "type": "payload",
      },
      {
        "title": "Bill Payment",
        "description": "",
        "payload": "bill_payment",
        "type": "payload",
      },
    ]
    
