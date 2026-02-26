def run():
    global slot_reinput
    global slot_user_acc_dict
    global slot_loan_due_ccy
    global slot_loan_due_amount
    global slot_loan_due_date
    global slot_loan_number
    global slot_user_loan_type
    global slot_reinput
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_loan_choice
    #print("validating loan choice input....")
    #print(f"user_loan_choice =========> {slot_user_loan_choice}")
    user_loan_choice = slot_user_loan_choice.upper().strip()
    slot_reinput = "false"
    if user_loan_choice in slot_user_acc_dict:
        #print("user input is valid....")
        slot_loan_due_ccy = slot_user_acc_dict[user_loan_choice]["ccy"]
        slot_loan_due_amount = slot_user_acc_dict[user_loan_choice]["amount"]
        slot_loan_due_date = slot_user_acc_dict[user_loan_choice]["date"]
        slot_loan_number = slot_user_acc_dict[user_loan_choice]["acc_num"]
        slot_user_loan_type = slot_user_acc_dict[user_loan_choice]["product_type"]
        #print(f"Loan ==== > {slot_loan_number}, currenct ===> {slot_loan_due_ccy}, Amount =====> {slot_loan_due_amount}, loan_type =====> {slot_user_loan_type}")
    else:
        #print("invalid input...")
        slot_reinput = "true"
