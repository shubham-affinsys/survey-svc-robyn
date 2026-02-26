def run():
    global slot_user_loan_choice
    global slot_ask_loan_input
    global slot_loan_type
    global slot_user_loan_choice
    global slot_ask_loan_input
    global slot_loan_type
    global slot_home_finance_accounts
    global slot_user_loan_choice
    global slot_ask_loan_input
    global slot_user_loan_choice
    global slot_ask_loan_input
    global slot_home_finance_accounts
    global slot_auto_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_personal_finance_accounts
    #print("User choice ===> ", slot_loan_type)
    slot_user_loan_choice = ""
    slot_ask_loan_input = "no"
    if "home" in slot_loan_type:
        if len(slot_home_finance_accounts) == 1:
            slot_user_loan_choice = slot_home_finance_accounts[0]["title"]
            #print("user has one home loan.. set loan details.. ", slot_user_loan_choice)
        else:
            #print("user wants to view home loans... ask to choose")
            slot_ask_loan_input = "home"
    
    elif "auto" in slot_loan_type:
        if len(slot_auto_finance_accounts) == 1:
            slot_user_loan_choice = slot_auto_finance_accounts[0]["title"]
            #print("user has one auto loan.. set loan details..", slot_user_loan_choice)
        else:
            #print("user wants to view auto loans... ask to choose")
            slot_ask_loan_input = "auto"
    else:
        if len(slot_personal_finance_accounts) == 1:
            slot_user_loan_choice = slot_personal_finance_accounts[0]["title"]
            #print("user has one personal loan.. set loan details.. ", slot_user_loan_choice)
        else:
            slot_ask_loan_input = "personal"
            #print("user wants to personal loans... ask to choose")
    #print("end of loan number ask or not check...")
    #print("slot_ask_loan_input ===> ", slot_ask_loan_input)
