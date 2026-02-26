def run():
    global slot_user_loan_type
    global slot_skip_loans_type_input
    global slot_abort
    global slot_msg
    global slot_user_acc_dict
    global slot_user_has_personal_finance
    global slot_user_has_auto_finance
    global slot_user_has_home_finance
    global slot_get_finance_accounts_response
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_user_acc_dict
    global slot_user_acc_dict
    global channel_id
    global slot_user_acc_dict
    global slot_user_has_home_finance
    global slot_msg
    global slot_user_acc_dict
    global slot_user_has_auto_finance
    global slot_user_has_personal_finance
    from collections import OrderedDict
    import lxml
    slot_user_loan_type = ""
    slot_skip_loans_type_input = "false"
    
    LOAN_TYPES = ALL_FINANCE_PRODUCT_IDENTIFIER_MAPPING
    
    slot_abort = "yes"
    
    slot_msg = ""
    slot_user_acc_dict = {}
    
    slot_user_has_personal_finance = "no"
    slot_user_has_auto_finance = "no"
    slot_user_has_home_finance = "no"
    
    
    temp_response_dict_accounts = remove_namespace(slot_get_finance_accounts_response)
    response_dict_accounts = {}
    response_dict_accounts = temp_response_dict_accounts["Envelope"]["Body"]["GetFinanceAccountListResponse"]["MessageResponseBody"]
    
    
    # Success status code
    if response_dict_accounts['TransactionInformation']['TransactionFlag'] == "S":
        
        # Case when user has only one Finance
        if type(response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']) == OrderedDict:        # print("single loan account....")
            loan_details = response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']
            if loan_details["ProductIdentifier"].strip() in LOAN_TYPES:
    
                slot_user_acc_dict = {
                        loan_details['FlexcubeContractRefNo']: {
                            "acc_num": loan_details['FlexcubeContractRefNo'],
                            "product_code": loan_details["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                            "date": loan_details['NextPaymentDate'] if loan_details['NextPaymentDate'] else "",
                            "amount": loan_details['NextPaymentAmount'] if loan_details['NextPaymentAmount'] else "",
                            "ccy": loan_details['Currency'],
                            "start_date": loan_details["OriginalStartDate"],
                            "maturity_date": loan_details["MaturityDate"],
                            "outstanding_amount": loan_details["OutstandingBalanceAmount"]
                        }
                }
            else:
                pass
            
        # Case where he has more than one Finance
        else:
            
            # Iterate over Finances and map it in a dictionary 
            for account in response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']:
                if account["ProductIdentifier"].strip() in LOAN_TYPES:
                    
                        slot_user_acc_dict[account["FlexcubeContractRefNo"]] = {
                            "acc_num": account["FlexcubeContractRefNo"],
                            "product_code": account["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[account["ProductIdentifier"].strip()],
                            "date": account["NextPaymentDate"] if account["NextPaymentDate"] else "",
                            "amount": account["NextPaymentAmount"] if account['NextPaymentAmount'] else "",
                            "ccy": account["Currency"],
                            "start_date": account["OriginalStartDate"],
                            "maturity_date": account["MaturityDate"],
                            "outstanding_amount": account["OutstandingBalanceAmount"]
                        }
                else:
                    pass
         
        # Check if dictionary is empty       
        if len(slot_user_acc_dict) == 0:
            slot_abort = "no"
        
        
        # if dict is not empty
        else:
            slot_abort = "no"
            
            # Iterate over finances and flag them yes
            for k,v in slot_user_acc_dict.items():
                if v.get("product_type") == "Home Finance":
                    slot_user_has_home_finance = "yes"
    
                elif v.get("product_type") == "Auto Finance":
                    slot_user_has_auto_finance = "yes"
                
                elif v.get("product_type") == "Personal Finance":
                    slot_user_has_personal_finance = "yes"
                    
            
    else:
        slot_msg = response_dict_accounts['FaultDetails']['ErrorDescription']
        if "no " in slot_msg.lower():
            slot_abort = "no"
            slot_msg = "Unable to process your request. Please try after some time."
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            # slot_final_log_to_producer = log_stage("Final Response","Goal Not Completed","No Finance Account Found")
        else:
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Finance List API Failed")
            slot_abort = "yes"
        
        
    
    
