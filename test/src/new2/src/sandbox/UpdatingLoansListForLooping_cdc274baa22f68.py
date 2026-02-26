def run():
    global slot_user_acc_dict
    global slot_loan_details
    global slot_len_user_acc_dict
    global slot_user_acc_dict
    global slot_loan_details
    global slot_user_acc_dict
    global slot_loan_number
    global slot_user_acc_dict
    global slot_len_user_acc_dict
    global slot_loan_selected
    global slot_skip_loans_type_input
    global slot_loan_number
    global slot_loan_details
    global slot_home_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_skip_loans_type_input
    global slot_loan_due_ccy
    global slot_loan_due_amount
    global slot_loan_due_date
    global slot_user_loan_type
    global slot_loan_number
    global slot_user_acc_dict
    global slot_loan_type
    global slot_user_acc_dict
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_user_acc_dict
    global slot_home_finance_accounts
    global slot_user_acc_dict
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    #print("loans dict before deleting selected loan... ", slot_user_acc_dict)
    
    del slot_user_acc_dict[slot_loan_number]
    #print("slot_loan_type ===> ", slot_loan_type)
    #print("Loans dict after deleting user selected loan.. ==============> ", slot_user_acc_dict)
    
    #print("filtering accounts based on user selected loan type....", slot_loan_type)
    temp_slot_user_acc_dict = {}
    for k,v in slot_user_acc_dict.items():
        if v["product_type"].lower() == slot_loan_type:
            temp_slot_user_acc_dict[k] = v
        else:
            pass
    slot_user_acc_dict = temp_slot_user_acc_dict
    #print("Loans after filtering... ", slot_user_acc_dict)
    
    
    slot_loan_details = {}
    slot_len_user_acc_dict = len(slot_user_acc_dict)
    #print("User chosen finance type... ===> ", slot_loan_type)
    if slot_len_user_acc_dict == 0:
        #print("no other loans to loop...")
        pass
    else:
        #print("setting loans automatically...")
        slot_loan_selected = "yes"
        slot_skip_loans_type_input= "true"
        #print("setting loan numbers, amount, date etc...")
        loan_number = slot_user_acc_dict[list(slot_user_acc_dict.keys())[0]]
        #print(f'loan number: {loan_number} of type {type(loan_number)}')
        slot_loan_number = loan_number
        slot_loan_details = {
            "acc_num": loan_number["acc_num"],
            "date": loan_number['date'],
            "amount": loan_number['amount'],
            "ccy": loan_number['ccy'],
            "product_type": loan_number['product_type']
        }
    
    if slot_user_acc_dict:
        slot_home_finance_accounts = []
        slot_personal_finance_accounts = []
        slot_auto_finance_accounts = []
        for k,v in slot_user_acc_dict.items():
            if v['product_type'] == "Home Finance":
                slot_home_finance_accounts.append({
                    "title": k + " " * 10,
                    "payload": k.lower(),
                    "type": "payload",
                })
            elif v['product_type'] == "Personal Finance":
                slot_personal_finance_accounts.append({
                    "title": k + " " * 10,
                    "payload": k.lower(),
                    "type": "payload",
                })
            else:
                slot_auto_finance_accounts.append({
                    "title": k + " " * 10,
                    "payload": k.lower(),
                    "type": "payload",
                })
    
    if slot_loan_details:
        slot_skip_loans_type_input = "true"
        slot_loan_due_ccy = slot_loan_details["ccy"]
        slot_loan_due_amount = slot_loan_details["amount"]
        slot_loan_due_date = slot_loan_details["date"]
        slot_user_loan_type = slot_loan_details["product_type"]
        slot_loan_number = slot_loan_details["acc_num"]
