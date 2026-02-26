def run():
    global slot_abort
    global slot_row
    global slot_msg
    global slot_iban_letter_acc_mapping
    global slot_iban_button_list
    global slot_acc_bal_response
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_account_selection
    global slot_user_selected_acc_num_liab
    global slot_acc_num
    global slot_abort
    global slot_msg
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_iban_letter_acc_mapping
    global slot_abort
    global slot_iban_selection
    global channel_id
    global slot_iban_letter_acc_mapping
    global slot_iban_letter_acc_mapping
    global slot_iban_button_list
    global slot_iban_letter_acc_mapping
    global slot_iban_button_list
    global slot_iban_letter_acc_mapping
    import json
    import hashlib
    from datetime import datetime
    
    
    response_dict_bal = xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_row = []
    slot_msg = ""
    
    
    def get_acc_open_date(account_opening_date):
        date_object = datetime.strptime(account_opening_date, "%d-%b-%Y")
        formatted_date = date_object.strftime("%Y%m%d")
        return formatted_date
    
    
    slot_iban_letter_acc_mapping = {}
    slot_iban_button_list = []
    try:
        if get_value_of(response_dict_bal, "AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal, "AccountDetail")) != list:
                temp = []
                temp.append(get_value_of(response_dict_bal, "AccountDetail"))
            else:
                temp = get_value_of(response_dict_bal, "AccountDetail")
            for x in temp:
                if (
                    x.get("RecordStatement") == "O"
                    # and x.get("Currency") == "AED"
                    # and x.get("AccountStatus") == "N"
                    # and x.get("JointAccountFlag") == "S"
                ):
                    acc_type = ""
                    if x.get("AccountClass").startswith("SA"):
                        acc_type = "SA"
                    elif x.get("AccountClass").startswith("CA"):
                        acc_type = "CA"
                    else:
                        continue
    
                    iban_num = x.get("IBANAccountNumber")
                    acc_num = x.get("AccountIdentifier")
                    slot_iban_letter_acc_mapping[acc_num] = {
                        "acc_type": acc_type,
                        "iban_num":iban_num,
                        "acc_num": x.get("AccountIdentifier"),
                        "currency":x.get("Currency"),
                        "branch_id": x.get("BranchIdentifier"),
                        "iban_num": x.get("IBANAccountNumber"),
                        "acc_open_date": get_acc_open_date(x.get("AccountOpeningDate"))
                    }
    
            slot_abort = "no"
            if len(slot_iban_letter_acc_mapping) == 0:
                slot_account_selection = {}
                slot_user_selected_acc_num_liab = ""
                slot_acc_num = ""
                slot_abort = "no_accounts_found"
                slot_msg = "Please apply for a liability letter to proceed with the request"
    
            elif len(slot_iban_letter_acc_mapping) == 1:
                # print("user has single account.. setting details...")
                slot_abort = "one_acc"
                slot_iban_selection = [
                    i.get("acc_num") for i in slot_iban_letter_acc_mapping.values()
                ][0]
    
            else:
                slot_iban_button_list.append({
                    "title":"Select All",
                    "payload":"select_all",
                    "description":"",
                    "type":"payload"
                })
                for acc_dict in slot_iban_letter_acc_mapping.values():
                    slot_iban_button_list.append(
                        {
                            "title": "Current" if acc_dict.get("acc_type") == "CA" else "Savings",
                            "description": acc_dict.get("acc_num")[:3]
                            + "-"
                            + acc_dict.get("acc_num")[3:6]
                            + "-"
                            + acc_dict.get("acc_num")[6:8]
                            + "X" * 5
                            + "-"
                            + acc_dict.get("acc_num")[-2:],
                            "payload": acc_dict.get("acc_num"),
                            "type": "payload",
                        }
                    )
    
        elif get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal, "ErrorDescription")
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "System Aborted",
                "Get Account List API Invalid Response",
            )
            # slot_final_status="System Aborted"
    
    except Exception as e:
        print()
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            "Get Account List API Invalid Response",
        )
    
