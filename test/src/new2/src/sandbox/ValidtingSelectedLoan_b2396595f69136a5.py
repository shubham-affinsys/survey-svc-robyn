def run():
    global slot_reinput
    global slot_loan_number
    global slot_loan_number
    global slot_user_loans_dict
    global slot_reinput
    global slot_loan_number
    slot_reinput = "no"
    # print(f"slot_loan_number =====> {slot_loan_number}")
    slot_loan_number = slot_loan_number.upper()
    if slot_loan_number in slot_user_loans_dict:
        pass
    else:
        slot_reinput = "yes"
        
    # print(f"slot_reinput value at end of loan selection =====> {slot_reinput}")
