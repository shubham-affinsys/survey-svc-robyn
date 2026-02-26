def run():
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_user_acc_list
    global slot_acc_num
    global slot_one_acc
    global slot_branch_id
    global slot_acc_bal_response
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_acc_num
    global slot_branch_id
    global slot_acc_type
    global slot_one_acc
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_user_acc_list
    global slot_abort
    global channel_id
    global slot_abort
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_list
    global slot_abort
    global slot_user_acc_list
    global slot_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_user_acc_list
    global slot_acc_list
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    #print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    slot_msg = ""
    slot_user_acc_dict = {}
    slot_user_acc_list = []
    slot_acc_num = ""
    slot_one_acc = None
    slot_branch_id = ""
    try:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")    
            for x in temp:
                if x.get("RecordStatement")=="O":
                    if x.get("AccountClass").startswith('SA'):
                        acc_type = "Savings"
                        slot_abort = "no"
                    elif x.get("AccountClass").startswith('CA'):
                        acc_type = "Current"
                        slot_abort = "no"
                    else:
                        continue
                    slot_user_acc_dict[x["AccountIdentifier"]] = {
                        "acc_type": acc_type,
                        "acc_num": x.get("AccountIdentifier"),
                        "branch_id": x.get("BranchIdentifier"),
                        "acc_type": acc_type
                    }
                    slot_user_acc_list.append(x.get("AccountIdentifier"))
                    acc_num = x.get("AccountIdentifier")
                    slot_acc_list.append({
                    "title": acc_type + ": "+ acc_num[:3] + "-" + acc_num[3:6]+"-"+acc_num[6:8]+"XXXXX-"+ acc_num[-2:],
                    "payload": x.get("AccountIdentifier"),
                    "type": "payload"
                })
            
            if len(slot_user_acc_list) == 1:
                slot_abort = "one_acc"
                slot_acc_num = slot_user_acc_dict[slot_user_acc_list[0]]["acc_num"]
                slot_branch_id = slot_user_acc_dict[slot_user_acc_list[0]]["branch_id"]
                slot_acc_type = slot_user_acc_dict[slot_user_acc_list[0]]["acc_type"]
                slot_one_acc = "yes"
                
            elif len(slot_user_acc_list) == 0:
                slot_abort = "no_acc"
            
            else:
                slot_acc_list.extend([{
                    "title": "Go Back",
                    "description":"",
                    "payload": "back",
                    "type":"payload"
                },{
                    "title": "Main Menu",
                    "description":"",
                    "payload": "main menu",
                    "type":"payload"
                }])    
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
            #slot_logging_to_producer = log_stage("Fetch Transaction Data","Fetch Account Balance API Failed")
            #slot_final_status="System Aborted"
            slot_txn_log_to_producer = log_stage("System Aborted",None)
    
    except:
        slot_msg = "You don't have any transactions in DIB to show the last 5 transactions."
        slot_abort ="yes"
        #slot_logging_to_producer = log_stage("Fetch Transaction Data","No Account Found")
        #slot_final_status="User Aborted"
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Transaction Found")
    #print("slot acc list",slot_acc_list)
    #print("user acc dictionary",slot_user_acc_dict)
    #print("user acc list",slot_user_acc_list)
    #print("slot abort",slot_abort)
    
