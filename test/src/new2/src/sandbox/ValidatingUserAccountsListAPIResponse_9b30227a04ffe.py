def run():
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_joint_acc_flag
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global channel_id
    global channel_id
    global channel_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_acc_num
    global slot_branch_id
    global slot_joint_acc_flag
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_user_acc_dict
    global channel_id
    global channel_id
    global slot_abort
    global slot_acc_list
    global slot_user_acc_dict
    global slot_acc_num
    global slot_user_acc_dict
    global slot_acc_num
    import json
    
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    slot_msg = ""
    slot_user_acc_dict = {}
    user_acc_list = []
    slot_joint_acc_flag = ""
    temp_details = remove_namespace(slot_acc_bal_response)
    taccount_details = temp_details['Envelope']['Body']["GetAccountDetailsResponse"]["MessageResponseBody"]
    slot_interactive_list_title = "Select an option"
    interactive_list_subtitle = None
    # print("setting account details from response....")
    if "FaultDetails" in taccount_details:
        if "ErrorCode" in taccount_details["FaultDetails"] and taccount_details["FaultDetails"]["ErrorCode"] == "IF-XML-007":
            slot_abort = "no_accounts_found"
            slot_msg = "You don't have any account in DIB to make the payment"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Account Found")
        
        else:
            # print("error.... ")
            slot_msg = "Unable to process your request as " + taccount_details["FaultDetails"]["ErrorDescription"]
            # print("slot_msg ===> ", slot_msg)
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Account List API Failed")
            slot_final_log_to_producer = log_stage("Final Response","System Aborted")
    else:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            # print("getting account list..............")
            
            temp=[]
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")
            # print("Temp list values =====> ", temp)
            for x in temp:
                #if x.get("RecordStatement")=="O" and x.get("Currency")=="AED":
                if x.get("RecordStatement")=="O" and x.get("Currency") == "AED" and x.get("AccountStatus") == "N" and x.get("JointAccountFlag")=="S":    
                #if x.get("RecordStatement")=="O" and x.get("Currency")=="AED" and x.get("JointAccountFlag")=="S":    
                    if x.get("AccountClass").startswith('SA'):
                        temp_type = "SA"
                        slot_abort = "no"
                    elif x.get("AccountClass").startswith('CA'):
                        temp_type = "CA"
                        slot_abort = "no"
                    else:
                        continue
                    # print("AccountIdentifier ===> ", x.get("AccountIdentifier"))
                    slot_user_acc_dict[x.get("AccountIdentifier")] = {
                        "acc_num": x.get("AccountIdentifier"),
                        "branch_id": x.get("BranchIdentifier"),
                        "joint_acc_flag": x.get("JointAccountFlag")
                    }
                    user_acc_list.append(x.get("AccountIdentifier"))
                    slot_acc_list.append({
                    "title": temp_type + ": " +""+ x.get("AccountIdentifier")[:3] + "-" + x.get("AccountIdentifier")[3:6] + "-" + x.get("AccountIdentifier")[6:8]+"X"*5 +  "-" + x.get("AccountIdentifier")[-2:]+"",
                    "description":"",
                    "payload": x.get("AccountIdentifier"),
                    "type": "payload"
                })
            # print("slot_acc_list ===> ", slot_acc_list)
            if len(user_acc_list) == 0:
                slot_abort = "no_accounts_found"
                slot_msg = "You don't have any account in DIB to make the payment"
                #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Accounts Found")
                #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Account Found")
            elif len(user_acc_list) == 1:
                # print("user has single account.. setting details...")
                slot_abort = "one_acc"
                slot_acc_num = user_acc_list[0]
                # slot_user_acc_dict[x["AccountIdentifier"]]["acc_num"]
                slot_branch_id = slot_user_acc_dict[slot_acc_num]["branch_id"]
                slot_joint_acc_flag = slot_user_acc_dict[slot_acc_num]["joint_acc_flag"]
                # print("user account ===> ", slot_acc_num)
                
              
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            temp_msg = get_value_of(response_dict_bal,"ErrorDescription")
            if "no record" in temp_msg.lower():
                # print("no accounts found for user...")
                slot_abort = "no_accounts_found"
                slot_msg = "You don't have any account in DIB to make the payment"
                #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Accounts Found")
                #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Account Found")
            else:
                slot_msg = "Unable to process your request as " + temp_msg
                #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Account List API Failed")
                #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Account List API Failed")
    
    
    
    
    
    
    """
    
    import json
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    slot_msg = ""
    slot_user_acc_dict = {}
    user_acc_list = []
    if get_value_of(response_dict_bal,"AccountDetail"):
        slot_abort = "no"
        accountdetails=get_value_of(response_dict_bal,"AccountDetail")
        if type(accountdetails)!= list:
            temp=[]
            temp.append(accountdetails)
        else:
            temp=accountdetails
        for x in temp:
            slot_user_acc_dict[x.get("AccountIdentifier")] = {
                "acc_num": x.get("AccountIdentifier"),
                "branch_id": x.get("BranchIdentifier")
            }
            user_acc_list.append(x.get("AccountIdentifier"))
            slot_acc_list.append({
            "title": mask_account_numbers(x.get("AccountIdentifier")),
            "payload": x.get("AccountIdentifier"),
            "type": "payload"
        })
        if len(user_acc_list) == 0:
            slot_abort = "no_accounts_found"    
        elif len(user_acc_list) == 1:
            slot_abort = "one_acc"
            slot_acc_num = slot_user_acc_dict[x["AccountIdentifier"]]["acc_num"]
            slot_branch_id = slot_user_acc_dict[x["AccountIdentifier"]]["branch_id"]
            
    
    
    elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
        slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
        
    # print("slot acc list",slot_acc_list)
    # print("user acc dictionary",slot_user_acc_dict)
    # print("slot_acc_num",slot_acc_num)
    
    
    
    
    
    
    
    
    
    import json
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_row=[]
    slot_msg = ""
    try:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            slot_abort = "no"
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")
            for x in temp:
                acc_type = ""
                if "SA" in x.get("AccountClass"):
                    acc_type = "Saving"
                if "CA" in x.get("AccountClass"):
                    acc_type = "Current"
                acc_num = x.get("AccountIdentifier")   
                slot_row.append({
                "logo": "https://drive.google.com/uc?export=view&id=1hU7tRhHMifrkOAVSgiwgyEH97iz34K1o",
                        "acc_type": acc_type,
                        "acc_no": acc_num[:8] + "-XXXXX-"+ acc_num[-2:],
                        "currency": x.get("Currency"),
                        "balance": x.get("AvailableBalance")
            })
              
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
    except:
        slot_abort = "yes"
        slot_msg = "No Account Found"
    slot_row = json.dumps(slot_row)
    # print("slot_row",slot_row)
    
    """
