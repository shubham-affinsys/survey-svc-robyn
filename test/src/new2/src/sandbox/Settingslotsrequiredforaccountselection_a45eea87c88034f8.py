def run():
    global slot_total_payable_amount
    global slot_total_margin_money
    global slot_user_amount_input
    global slot_total_margin_money
    global slot_initial_date
    global slot_AF_PROCESSING_FEE_GL
    global slot_AF_PROCESSING_FEE_BRANCH
    global slot_AF_PROCESSING_FEE_TRANSACTIONCODE
    global slot_AF_PROCESSING_FEE_DESC
    global slot_AF_MARGIN_MONEY_GL
    global slot_AF_MARGIN_MONEY_BRANCH
    global slot_AF_MARGIN_MONEY_TRANSACTIONCODE
    global slot_AF_MARGIN_MONEY_DESC
    global slot_AF_PROCESSING_FEE_DESC
    global slot_customer_scheme
    global slot_FinnOneAPSID
    slot_total_payable_amount = slot_total_margin_money
    slot_user_amount_input = slot_total_margin_money
    
    _, current_date = get_current_uae_date()
    slot_initial_date = (str(current_date).split()[0]).replace("-", "") 
    
    AF_SCHEME_DESC = {
        "210": "NEW - DIB STAFF",
        "211": "USED - DIB STAFF",
        "942": "NEW - STL",
        "929": "USED - STL",
        "930": "NEW - SALARIED PDC",
        "931": "USED - SALARIED PDC"
    }
    
    slot_AF_PROCESSING_FEE_GL = get_env_or_default("AF_PROCESSING_FEE_GL", "331520005")
    slot_AF_PROCESSING_FEE_BRANCH = get_env_or_default("AF_PROCESSING_FEE_BRANCH", "997")
    slot_AF_PROCESSING_FEE_TRANSACTIONCODE = get_env_or_default("AF_PROCESSING_FEE_TRANSACTIONCODE", "DFT")
    slot_AF_PROCESSING_FEE_DESC = str(slot_FinnOneAPSID) + " " + AF_SCHEME_DESC[slot_customer_scheme]
    
    
    slot_AF_MARGIN_MONEY_GL = get_env_or_default("AF_MARGIN_MONEY_GL", "139010004")
    slot_AF_MARGIN_MONEY_BRANCH = get_env_or_default("AF_MARGIN_MONEY_BRANCH", "997")
    slot_AF_MARGIN_MONEY_TRANSACTIONCODE = get_env_or_default("AF_MARGIN_MONEY_TRANSACTIONCODE", "DFT")
    slot_AF_MARGIN_MONEY_DESC = slot_AF_PROCESSING_FEE_DESC
    
    
    # slot_AF_DEBIT_TRANSACTIONCODE = get_env_or_default("AF_DEBIT_TRANSACTIONCODE", "PEN")
    # slot_AF_DEBIT_DESC = get_env_or_default("AF_DEBIT_DESC", "Auto Finance Processing Fee and Margin Money")
    
