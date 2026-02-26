def run():
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_user_acc_list
    global slot_acc_num
    global slot_one_acc
    global slot_branch_id
    global slot_joint_acc_flag
    global slot_acc_bal_response
    global slot_abort
    global slot_abort
    global slot_acc_num
    global slot_branch_id
    global slot_acc_type
    global slot_joint_acc_flag
    global slot_one_acc
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_msg
    global slot_logging_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_user_acc_list
    global slot_abort
    global slot_msg
    global channel_id
    global channel_id
    global channel_id
    global channel_id
    global slot_abort
    global slot_user_acc_dict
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
    slot_joint_acc_flag = ""
    try:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")    
            for x in temp:
                #if x.get("RecordStatement")=="O" and x.get("Currency")=="AED" and x.get("JointAccountFlag")=="S":
                if x.get("RecordStatement")=="O" and x.get("Currency") == "AED" and x.get("AccountStatus") == "N" and x.get("JointAccountFlag")=="S":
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
                        "acc_type": acc_type,
                        "joint_acc_flag": x.get("JointAccountFlag")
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
                slot_joint_acc_flag = slot_user_acc_dict[slot_user_acc_list[0]]["joint_acc_flag"]
                slot_one_acc = "yes"
                
            elif len(slot_user_acc_list) == 0:
                slot_abort = "no_acc"
                slot_msg = "You don't have any Account in DIB"
            
            else:
                slot_acc_list.extend([{
                    "title": "Go Back",
                    "description":"",
                    "payload": "sub menu",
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
            slot_txn_log_to_producer = log_stage("System Aborted","Get Account List API Invalid Response")
        else:
            slot_msg = "Oops! cannot fetch details now. Please try after sometime."
            slot_abort ="yes"
            slot_txn_log_to_producer = log_stage("System Aborted","Get Account List API Invalid Response")
    
    
    except:
        slot_abort ="yes"
        if "no " in get_value_of(response_dict_bal,"ErrorDescription").lower():
            slot_msg = "You don't have any Account in DIB."
            slot_logging_to_producer = log_stage("Fetch Transaction Data","No Account Found")
        else:
            slot_msg = "Unfortunately, we are not able to process your request at this point of time."
            slot_txn_log_to_producer = log_stage("System Aborted","Get Account List API Invalid Response")
    #print("slot acc list",slot_acc_list)
    #print("user acc dictionary",slot_user_acc_dict)
    #print("user acc list",slot_user_acc_list)
    #print("slot abort",slot_abort)
    
