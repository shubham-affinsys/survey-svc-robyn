def run():
    global slot_abort
    global slot_valid_accounts
    global slot_row
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_user_acc_list
    global slot_user_acc_list_temp
    global slot_payment_accounts_found
    global slot_btn
    global slot_acc_bal_response
    global slot_abort
    global slot_user_acc_list
    global slot_row
    global slot_row
    global slot_row
    global slot_row
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_abort
    global slot_txn_log_to_producer
    global slot_payment_accounts_found
    global slot_user_acc_list_temp
    global slot_user_acc_list
    global slot_user_acc_list_temp
    global slot_row
    global slot_row
    global slot_user_acc_list
    global slot_payment_accounts_found
    global slot_account_selection_img_title
    global slot_account_selection_img_title
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_acc_num
    global slot_branch_id
    global slot_one_acc
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_valid_accounts
    global slot_user_acc_dict
    global slot_row
    global slot_row
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list_temp
    global channel_id
    global slot_user_acc_list_temp
    global channel_id
    global slot_valid_accounts
    global slot_row
    global slot_acc_list
    global slot_row
    global slot_user_acc_list
    global slot_btn
    global slot_btn
    global slot_abort
    global slot_total_payable_amount
    global slot_user_acc_list_temp
    global slot_user_acc_list_temp
    global slot_abort
    global slot_user_acc_list_temp
    global slot_user_acc_list
    global slot_valid_accounts
    import json
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "no"
    slot_valid_accounts = []
    slot_row=[]
    slot_acc_list = []
    slot_msg = ""
    slot_user_acc_dict = {}
    slot_user_acc_list = []
    slot_user_acc_list_temp = []
    slot_payment_accounts_found = "no"
    slot_btn = []
    try:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")
            for x in temp:
                if x.get("RecordStatement")=="O" and x.get("Currency") == "AED" and x.get("AccountStatus") == "N" and x.get("JointAccountFlag")=="S":
                    acc_num = x.get("AccountIdentifier")   
                    acc_num = acc_num[:3] + "-" + acc_num[3:6]+"-"+acc_num[6:8]+"XXXXX-"+ acc_num[-2:]
                    acc_type = ""
                    if x.get("AccountClass") == 'SA01':
                        acc_type = "Savings"
                        slot_abort = "no"
                    elif x.get("AccountClass") == 'CA01':
                        acc_type = "Current"
                        slot_abort = "no"
                    else:
                        continue
    
                    if float(x.get("AvailableBalance")) >= slot_total_payable_amount:
                        slot_valid_accounts.append(x.get("AccountIdentifier"))
    
                    slot_user_acc_list_temp.append({
                        "acc_num":x.get("AccountIdentifier"),
                        "balance": f'{float(x.get("AvailableBalance")):,.2f}',
                        "branch_id": x.get("BranchIdentifier"),
                        "balance_float": float(x.get("AvailableBalance")),
                        "acc_type":acc_type
                    })
    
                    # slot_user_acc_dict[x["AccountIdentifier"]] = {
                    #     "acc_type": acc_type,
                    #     "acc_num": x.get("AccountIdentifier"),
                    #     "branch_id": x.get("BranchIdentifier"),
                    #     "acc_type": acc_type,
                    #     "balance": f'{float(x.get("AvailableBalance")):,.2f}',
                    #     "balance_float": float(x.get("AvailableBalance"))
                    # }
                    # slot_row.append({
                    #     "logo": MINIO_URL_INTERNAL+"/files/picsum_assets/accounts.png",
                    #     "acc_type": acc_type,
                    #     "acc_no": acc_num,
                    #     "currency": x.get("Currency"),
                    #     "balance": f'{float(x.get("AvailableBalance")):,.2f}',
                    #     "balance_float": float(x.get("AvailableBalance"))
                    # })
                    # slot_acc_list.append({
                    #     "title": acc_type + ": "+ acc_num[:2] + "XXXXX" + acc_num[-3:],
                    #     "payload": x.get("AccountIdentifier"),
                    #     "type": "payload"
                    # })
    
    
            # if slot_valid_acc_found:
    
    
            if len(slot_user_acc_list_temp) == 0:
                slot_abort = "no_acc"
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "No Active Accounts Found")
    
            if len(slot_user_acc_list_temp) == 1:
                slot_abort = "one_acc"
                slot_acc_num = slot_user_acc_list_temp[0]["acc_num"]
                slot_branch_id = slot_user_acc_list_temp[0]["branch_id"]
                #slot_acc_type = [slot_user_acc_list_temp[0]]["acc_type"]
                slot_one_acc = "yes"
                
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted", f"Account List Service Invalid ErrorCode - {get_value_of(response_dict_bal,'FaultDetails').get('ErrorCode')}")
           
    
    except Exception as e:
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted", f"Account List API Invalid Response - {str(e)[:40]}")
    
    if slot_abort not in ["yes", "no_acc"] :
    
        if len(slot_valid_accounts) > 0:
            slot_payment_accounts_found = "yes"
            for account in slot_user_acc_list_temp:
                if account["acc_num"] in slot_valid_accounts:
                    slot_user_acc_list.append(account)
        else:
            slot_user_acc_list = slot_user_acc_list_temp
    
    
        for account in slot_user_acc_list:
            slot_user_acc_dict[account['acc_num']] = {
                "acc_type": account['acc_type'],
                "acc_num": account['acc_num'],
                "branch_id": account['branch_id'],
                "balance": account['balance'],
                "balance_float": account['balance_float']
            }
    
            slot_row.append({
                "logo": MINIO_URL_INTERNAL+"/files/picsum_assets/accounts.png",
                "acc_type": account['acc_type'],
                "acc_no": account['acc_num'][:3] + "-" + account['acc_num'][3:6]+"-"+account['acc_num'][6:8]+"XXXXX-"+ account['acc_num'][-2:],
                "currency": x.get("Currency"),
                "balance": account['balance'],
                "balance_float": account['balance_float']
            })
            
            slot_acc_list.append({
                "title": account['acc_type'] + ": "+ account['acc_num'][:2] + "XXXXX" + account['acc_num'][-3:],
                "payload": account['acc_num'],
                "type": "payload"
            })
    
        slot_row = sorted(list(slot_row),key = lambda i : i['balance_float'],reverse=True)
        slot_row = slot_row[:3] if len(slot_row)>3 else slot_row
        
        for element in slot_row:
            del element['balance_float']
        #slot_row = json.dumps(slot_row)
        slot_user_acc_list = sorted(list(slot_user_acc_list),key = lambda x : x['balance_float'],reverse=True)
        slot_user_acc_list = slot_user_acc_list[:3] if len(slot_user_acc_list)>3 else slot_user_acc_list
        # print("slot_user_acc_list",slot_user_acc_list)
        # print("slot_user_acc_dict",slot_user_acc_dict)
        # print("slot_row",slot_row)
        
        
        for i in slot_user_acc_list:
            acc_num = i["acc_num"]
            acc_type = i["acc_type"]
            slot_btn.append(
                {
                    "title": acc_type,
                    "payload": acc_num,
                    "description": acc_num[:3]
                    + "-"
                    + acc_num[3:6]
                    + "-"
                    + acc_num[6:8]
                    + "X" * 5
                    + "-"
                    + acc_num[-2:],
                    "type": "payload",
                }
            )
            
        if len(slot_user_acc_list) == 1:
            slot_btn.append(
                {
                    "title": "Cancel",
                    "payload": "cancel",
                    "description": "",
                    "type": "payload",
                }
            )
    
        slot_interactive_list_title = "Select Account"
        interactive_list_subtitle = ""
        
        if slot_payment_accounts_found == "no":
            slot_account_selection_img_title = "Account Balance"
        else:
            slot_account_selection_img_title = "Please select the account number to debit"
