def run():
    global slot_abort
    global slot_user_accounts_fstl
    global slot_afes_account_status
    global slot_abort
    global slot_afes_prefered_payment_list
    global slot_acc_bal_response
    global slot_acc_iterator
    global slot_afes_account_status
    global slot_abort
    global slot_abort
    global slot_afes_prefered_payment_list
    global slot_user_accounts_fstl
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_afes_prefered_payment_list
    global slot_afes_prefered_payment_list
    global slot_user_accounts_fstl
    global slot_user_accounts_fstl
    global channel_id
    import json
    
    response_dict_bal = xml_to_dict(slot_acc_bal_response)
    slot_abort = "yes"
    
    slot_user_accounts_fstl = {}
    
    
    if get_value_of(response_dict_bal, "AccountDetails") and get_value_of(response_dict_bal, "AccountDetails").get("AccountDetail"):
        accounts_from_api = []
        if type(get_value_of(response_dict_bal, "AccountDetail")) != list:
            accounts_from_api.append(get_value_of(response_dict_bal, "AccountDetail"))
        else:
            accounts_from_api = get_value_of(response_dict_bal, "AccountDetail")
    
        for account in accounts_from_api:
            if account.get("RecordStatement") == "O":
                if account.get("AccountClass").startswith("SA"):
                    acc_type = "Saving"
                elif account.get("AccountClass").startswith("CA"):
                    acc_type = "Current"
                else:
                    continue
    
                account |= {"acc_type": acc_type}
                slot_user_accounts_fstl[account["AccountIdentifier"]] = account
    
        slot_acc_iterator = list(slot_user_accounts_fstl.keys())
    
        if len(slot_user_accounts_fstl) == 0:
            slot_abort = "no_accounts_found"
    
        else:
            slot_abort = "no"
    
    elif get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode"):
    
        if get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode") == "IF-XML-007":
            slot_abort = "no_accounts_found"
    
        else:
            error_code = get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode")
            slot_msg = get_value_of(response_dict_bal, "ErrorDescription")
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "System Aborted",
                f"Get Account List API Invalid Response {error_code}",
            )
    
    slot_afes_account_status = slot_abort
    
    
    slot_afes_prefered_payment_list = []
    
    if slot_afes_account_status != "no_accounts_found":
        slot_afes_prefered_payment_list.append(
            {
                "title": "Account Debit",
                "payload": "account_debit",
                "type": "payload",
            }
        )
    
    else:
        slot_afes_prefered_payment_list.append(
            {
                "title": "Cash",
                "payload": "_cash",
                "type": "payload",
            }
        )
    
    
    slot_afes_prefered_payment_list.append(
        {
            "title": "Cheque",
            "payload": "_cheque",
            "type": "payload",
        }
    )
    
