def run():
    global slot_abort
    global get_loan_details_response
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_remaining_instalments
    global slot_abort
    global slot_rows
    global slot_loop_loans
    global channel_id
    global slot_user_loan_type
    global slot_loop_loans
    global slot_user_loan_type
    global slot_loan_due_date
    global slot_user_loan_type
    global slot_loan_due_ccy
    global slot_user_loan_type
    global slot_loop_loans
    global slot_loan_due_date
    global slot_remaining_instalments
    global slot_loan_number
    global slot_home_finance_accounts
    global slot_user_loan_type
    global slot_loop_loans
    global slot_personal_finance_accounts
    global slot_user_loan_type
    global slot_loan_due_date
    global slot_loan_due_amount
    global slot_auto_finance_accounts
    #print(f"Get Loan Details Response ===========> {get_loan_details_response}")
    temp_details = remove_namespace(get_loan_details_response)
    account_details = {}
    slot_abort = "yes"
    if "Envelope" in temp_details:
        account_details = temp_details["Envelope"]["Body"]["GetAccountDetailsResponse"]["MessageResponseBody"]
    else:
        account_details = temp_details["GetAccountDetailsResponse"]["MessageResponseBody"]
    
    if "FaultDetails" in account_details:
        slot_msg = account_details['FaultDetails']['ErrorDescription']
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Finance Details API Failed")
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Finance Details API Failed")
        #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
    else:
        slot_remaining_instalments = account_details["AccountInformation"]["FinanceAccountDetails"]["FinaceAccountDetail"]["NumberOfInstallmentOutstanding"]
        slot_abort = "no"
        logo_links = {
            "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
            "home": MINIO_URL_INTERNAL + "/files/picsum_assets/home_finance.png",
            "auto": MINIO_URL_INTERNAL + "/files/picsum_assets/auto%20finance.png"
        }
        temp_logo = ""
        if slot_user_loan_type == "Personal Finance":
            temp_logo = logo_links["personal"]
        elif slot_user_loan_type == "Auto Finance":
            temp_logo = logo_links["auto"]
        else:
            temp_logo = logo_links["home"]
        temp_date=slot_loan_due_date[:4] + slot_loan_due_date[4:6].lower() + slot_loan_due_date[6:]
        rows = [
            {
                "logo": temp_logo,
                "logo_title": slot_user_loan_type,
                "logo_subtitle1": slot_remaining_instalments + " months remaining",
                "logo_subtitle2": "Due on: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y'),
                "logo_subtitle3": "No: " + slot_loan_number,
                "currency": slot_loan_due_ccy,
                "balance": f'-{float(slot_loan_due_amount):,.2f}',
                "balance_type": "Installment Amount"
            }
        ]
        import json
        # slot_rows = json.dumps(rows)
        slot_rows = rows
        #print(f"slot_remaining_instalments ===> {slot_remaining_instalments}")
        #print(f"Rows ===> {slot_rows}")
        #print(f"Loan ==== > {slot_loan_number}, currenct ===> {slot_loan_due_ccy}, Amount =====> {slot_loan_due_amount}, loan_type =====> {slot_user_loan_type}")
        slot_loop_loans = "no"
        if slot_user_loan_type == "Home Finance" and len(slot_home_finance_accounts) > 1:
            #print("user has multiple home finance..")
            slot_loop_loans = "yes"
        elif slot_user_loan_type == "Personal Finance" and len(slot_personal_finance_accounts) > 1:
            #print("user has multiple personal finance..")
            slot_loop_loans = "yes"
        elif slot_user_loan_type == "Auto Finance" and len(slot_auto_finance_accounts) > 1:
            #print("user has multiple auto finance..")
            slot_loop_loans = "yes"
        #print("slot_loop_loans ===> ", slot_loop_loans)
