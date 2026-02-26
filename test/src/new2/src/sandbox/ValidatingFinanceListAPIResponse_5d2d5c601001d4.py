def run():
    global slot_user_loan_type
    global slot_skip_loans_type_input
    global slot_loan_selected
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_home_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_loan_details
    global slot_loan_type_buttons
    global slot_loan_type
    global slot_get_finance_accounts_response
    global slot_user_acc_dict
    global slot_loan_details
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_skip_loans_type_input
    global slot_loan_due_ccy
    global slot_loan_due_amount
    global slot_loan_due_date
    global slot_user_loan_type
    global slot_loan_number
    global slot_msg
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_loan_details
    global slot_user_acc_dict
    global slot_user_acc_dict
    global channel_id
    global channel_id
    global slot_abort
    global slot_loan_selected
    global slot_skip_loans_type_input
    global slot_loan_number
    global slot_loan_details
    global slot_abort
    global slot_loan_selected
    global slot_abort
    global slot_loan_selected
    global slot_skip_loans_type_input
    global slot_loan_type
    global slot_skip_loans_type_input
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global channel_id
    global channel_id
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_msg
    global slot_user_acc_dict
    global slot_loan_type_buttons
    global slot_home_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_user_acc_dict
    from collections import OrderedDict
    import lxml
    slot_user_loan_type = ""
    slot_skip_loans_type_input = "false"
    LOAN_TYPES = {
    "HF41": "Home Finance",
    "HF42": "Home Finance",
    "HF43": "Home Finance",
    "HF44": "Home Finance",
    "HF45": "Home Finance",
    "HF46": "Home Finance",
    "HF47": "Home Finance",
    "HF49": "Home Finance",
    "NB21": "Home Finance",
    "NB22": "Home Finance",
    "NB23": "Home Finance",
    "NB24": "Home Finance",
    "NB25": "Home Finance",
    "NB26": "Home Finance",
    "NB27": "Home Finance",
    "HF52": "Home Finance",
    "MO51": "Home Finance",
    "MO52": "Home Finance",
    "MO53": "Home Finance",
    "MO54": "Home Finance",
    "MO81": "Personal Finance",
    "MO82": "Personal Finance",
    "MO44": "Personal Finance",
    "MO56": "Personal Finance",
    "MO59": "Personal Finance",
    "MO60": "Personal Finance",
    "MO62": "Personal Finance",
    "MO66": "Personal Finance",
    "MO67": "Personal Finance",
    "MO76": "Personal Finance",
    "MO68": "Personal Finance",
    "MO73": "Personal Finance",
    "MO76": "Personal Finance",
    "MO55": "Personal Finance",
    "MO56": "Personal Finance",
    "MO57": "Personal Finance",
    "MO58": "Personal Finance",
    "MO41": "Auto Finance",
    "MO42": "Auto Finance",
    "MO43": "Auto Finance",
    "MO55": "Auto Finance",
    }
    USER_LOAN_TYPES = set()
    slot_loan_selected = "yes"
    # response_dict_accounts=xml_to_dict(slot_get_finance_accounts_response)
    # print(json.dumps(response_dict_accounts, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    slot_msg = ""
    slot_user_acc_dict = {}
    slot_home_finance_accounts = []
    slot_personal_finance_accounts = []
    slot_auto_finance_accounts = []
    slot_loan_details ={}
    slot_loan_type_buttons = []
    slot_loan_type = ""
    
    
    temp_response_dict_accounts = remove_namespace(slot_get_finance_accounts_response)
    #print("***********************************************")
    response_dict_accounts = {}
    response_dict_accounts = temp_response_dict_accounts["Envelope"]["Body"]["GetFinanceAccountListResponse"]["MessageResponseBody"]
    #print("checking loans response....")
    
    if response_dict_accounts['TransactionInformation']['TransactionFlag'] == "S":
        if type(response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']) == OrderedDict:
            #print("single loan account....")
            loan_details = response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']
            if loan_details["ProductIdentifier"].strip() in LOAN_TYPES:
                slot_loan_details = {
                        "acc_num": loan_details['FlexcubeContractRefNo'],
                        "date": loan_details['NextPaymentDate'],
                        "amount": loan_details['NextPaymentAmount'],
                        "ccy": loan_details['Currency'],
                        "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                        "product_code": loan_details["ProductIdentifier"].strip()
                        
                }
                slot_user_acc_dict = {
                        loan_details['FlexcubeContractRefNo']: {
                            "acc_num": loan_details['FlexcubeContractRefNo'],
                            "product_code": loan_details["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                            "date": loan_details['NextPaymentDate'],
                            "amount": loan_details['NextPaymentAmount'],
                            "ccy": loan_details['Currency']
                        }
                }
            # else:
            #     #print("loan is not in given list....")
            #     # slot_msg = "Oops! invalid finance type. Transaction aborted."
            #     # slot_abort = "yes"
        else:
            #print("Multiple loans ================>")
            for account in response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']:
                if account["ProductIdentifier"].strip() in LOAN_TYPES:
                        USER_LOAN_TYPES.add(LOAN_TYPES[account["ProductIdentifier"].strip()])
                        slot_user_acc_dict[account["FlexcubeContractRefNo"]] = {
                            "acc_num": account["FlexcubeContractRefNo"],
                            "product_code": account["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[account["ProductIdentifier"].strip()],
                            "date": account["NextPaymentDate"],
                            "amount": account["NextPaymentAmount"],
                            "ccy": account["Currency"]
                        }
                # else:
                    #print("loan is not in given list...")
                    # slot_msg = "Oops! invalid finance type. Transaction aborted"
                    # slot_abort = "yes"
        #print("Loans dict ==============> ", slot_user_acc_dict)
        if len(slot_user_acc_dict) == 0:
            slot_abort = "yes"
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            slot_final_log_to_producer = log_stage("Final Response","User Aborted")
        elif len(slot_user_acc_dict) == 1:
            slot_abort = "no"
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
        else:
            slot_abort = "no"
            slot_loan_selected = "no"
        
        if slot_abort == "no" and slot_loan_selected == "no":
            for item in USER_LOAN_TYPES:
                slot_loan_type_buttons.append({
                    "title": item,
                    "payload": item.lower()
                })
            
            if len(USER_LOAN_TYPES) == 1:
                slot_skip_loans_type_input = "true"
                slot_loan_type = list(USER_LOAN_TYPES)[0].lower()
            else:
                slot_skip_loans_type_input = "false"
        
        if slot_user_acc_dict:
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
    else:
        slot_msg = response_dict_accounts['FaultDetails']['ErrorDescription']
        if "no " in slot_msg.lower():
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Finance Account Found")
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
        else:
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Finance List API Failed")
            #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Finance Account List API Failed")
        slot_abort = "yes"
        
        
        
    # print("slot acc list =========> ",slot_user_acc_dict)
    # print("slot slot_personal_finance_accounts ===> ", slot_personal_finance_accounts)
    # print("slot_skip_loans_type_input ====> ", slot_skip_loans_type_input)
    
