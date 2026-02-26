def run():
    global slot_abort
    global slot_row
    global slot_msg
    global slot_acc_buttons
    global slot_rand_acc_mapping
    global slot_clr_acc_rows_picsum
    global slot_row
    global slot_clr_acc_abort
    global slot_abort
    global slot_acc_bal_response
    global slot_row
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_account_selection
    global slot_user_selected_acc_num_liab
    global slot_acc_num
    global slot_abort
    global slot_msg
    global channel_id
    global slot_rand_acc_mapping
    global slot_abort
    global slot_account_selection
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_rand_acc_mapping
    global slot_rand_acc_mapping
    global channel_id
    global slot_abort
    global slot_row
    global slot_acc_buttons
    global slot_rand_acc_mapping
    import json
    import hashlib
    
    response_dict_bal = xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_row = []
    slot_msg = ""
    
    
    
    slot_acc_buttons = []
    slot_rand_acc_mapping = {}
    
    try:
        if get_value_of(response_dict_bal, "AccountDetails") and  get_value_of(response_dict_bal, "AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal, "AccountDetail")) != list:
                temp = []
                temp.append(get_value_of(response_dict_bal, "AccountDetail"))
            else:
                temp = get_value_of(response_dict_bal, "AccountDetail")
            for x in temp:
                if x.get("RecordStatement")=="O" and x.get("Currency") == "AED" and x.get("AccountStatus") == "N" and x.get("JointAccountFlag")=="S":
                    acc_num = x.get("AccountIdentifier")
                    acc_num = (
                        acc_num[:3]
                        + "-"
                        + acc_num[3:6]
                        + "-"
                        + acc_num[6:8]
                        + "XXXXX-"
                        + acc_num[-2:]
                    )
                    acc_type = ""
                    if x.get("AccountClass").startswith("SA"):
                        acc_type = "Savings"
                        slot_abort = "no"
                    elif x.get("AccountClass").startswith("CA"):
                        acc_type = "Current"
                        slot_abort = "no"
                    else:
                        continue
                    slot_row.append(
                        {
                            "logo": MINIO_URL_INTERNAL + "/files/picsum_assets/accounts.png",
                            "acc_type": acc_type,
                            "acc_no": acc_num,
                            "currency": x.get("Currency"),
                            "balance": f'{float(x.get("AvailableBalance")):,.2f}',
                        }
                    )
                    hash_acc_num = hashlib.sha256(str(acc_num).encode("utf-8")).hexdigest()
                    slot_rand_acc_mapping[hash_acc_num] = x
                    slot_acc_buttons.append(
                        {
                            "title": acc_type,
                            "description":x.get("AccountIdentifier")[:3]
                            + "-"
                            + x.get("AccountIdentifier")[3:6]
                            + "-"
                            + x.get("AccountIdentifier")[6:8]
                            + "X" * 5
                            + "-"
                            + x.get("AccountIdentifier")[-2:],
                            "payload": hash_acc_num,
                            "type": "payload",
                        }
                    )
    
            # print("slot_acc_list ===> ", slot_acc_list)
            if len(slot_rand_acc_mapping) == 0:
                slot_account_selection = {}
                slot_user_selected_acc_num_liab = ""
                slot_acc_num = ""
                slot_abort = "no_accounts_found"
                slot_msg = "You don't have any account in DIB to make the payment"
            elif len(slot_rand_acc_mapping) == 1:
                # print("user has single account.. setting details...")
                slot_abort = "one_acc"
                slot_account_selection = [i for i in slot_rand_acc_mapping.values()][0]
                # print("user account ===> ", slot_acc_num)
        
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
    
    except:
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
        slot_txn_log_to_producer = log_stage("Final Response", "System Aborted", "Get Account List API Invalid Response"
            )
        # slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
        # slot_final_status="User Aborted"
    
    #slot_clr_acc_rows_picsum = slot_row = json.dumps(slot_row)
    # print("slot_row",slot_row)
    
    slot_clr_acc_abort = slot_abort
