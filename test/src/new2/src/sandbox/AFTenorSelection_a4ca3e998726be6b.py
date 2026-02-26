def run():
    global slot_tenor_list
    global slot_tenor_list_btns
    global slot_tenor_list
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_customer_etb_type
    global slot_ll_customer_type
    global slot_tenor_list_btns
    global slot_ll_customer_type
    global slot_acc_iban_number
    global slot_acc_type
    slot_tenor_list = ["12", "24", "36", "48", "60"]
    slot_tenor_list_btns = []
    
    
    for tenor in slot_tenor_list:
        slot_tenor_list_btns.append({
                "title": tenor + " " +"Months",
                "payload": tenor,
                "type": "payload"
            })
            
    
    slot_interactive_list_title = "Select Tenure"
    interactive_list_subtitle = ""
    
    print(f"slot_ll_customer_type --> {slot_ll_customer_type}")
    print(f"slot_acc_iban_number --> {slot_acc_iban_number}")
    print(f"slot_acc_type --> {slot_acc_type}")
    slot_customer_etb_type = slot_ll_customer_type
