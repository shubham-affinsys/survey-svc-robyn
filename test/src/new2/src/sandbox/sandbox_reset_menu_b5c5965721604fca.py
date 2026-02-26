def run():
    global slot_selected_loan
    global slot_loan_number
    global slot_loan_details
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_user_acc_dict
    global slot_selected_loan
    global slot_selected_loan
    slot_selected_loan = slot_selected_loan.upper()
    loan_number = slot_user_acc_dict[slot_selected_loan]
    slot_loan_number = loan_number
    slot_loan_details = {
        "acc_num": loan_number["acc_num"],
        "date": loan_number['date'],
        "amount": loan_number['amount'],
        "ccy": loan_number['ccy'],
        "product_type": loan_number['product_type'],
        "start_date": loan_number["start_date"],
        "maturity_date": loan_number["maturity_date"],
        "outstanding_amount": loan_number["outstanding_amount"]
    }
    
    
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    
