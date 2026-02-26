def run():
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_acc_bal_response
    global slot_abort
    global slot_abort
    global slot_acc_num
    global slot_branch_id
    global slot_abort
    global slot_user_acc_dict
    global slot_msg
    global slot_abort
    global slot_acc_list
    global slot_user_acc_dict
    global slot_user_acc_dict
    import json
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    #slot_msg = "Something Went Wrong"
    slot_msg = "You don't have a salary account."
    slot_user_acc_dict = {}
    user_acc_list = []
    
    if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
        if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
            temp=[]
            temp.append(get_value_of(response_dict_bal,"AccountDetail"))
        else:
            temp=get_value_of(response_dict_bal,"AccountDetail")
        for x in temp:
            if x.get("RecordStatement")=="O":
                if x.get("AccountClass").startswith('SA'):
                    acc_type = "Saving"
                    slot_abort = "no"
                elif x.get("AccountClass").startswith('CA'):
                    acc_type = "Current"
                    slot_abort = "no"
                else:
                    continue
                # print('x["AccountIdentifier"]', x["AccountIdentifier"])
                slot_user_acc_dict[x["AccountIdentifier"]] = {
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
            # print("slot_user_acc_dict", slot_user_acc_dict)
            slot_abort = "one_acc"
            slot_acc_num = slot_user_acc_dict[user_acc_list[0]]["acc_num"]
            slot_branch_id = slot_user_acc_dict[user_acc_list[0]]["branch_id"]
            
    
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
        
    
    """    
        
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
                acc_num = x.get("AccountIdentifier")   
                acc_num = acc_num[:3] + "-" + acc_num[3:6]+"-"+acc_num[6:8]+"XXXXX-"+ acc_num[-2:]
                acc_type = ""
                if "SA" in x.get("AccountClass"):
                    acc_type = "Saving"
                if "CA" in x.get("AccountClass"):
                    acc_type = "Current"
                
                slot_row.append({
                "logo": "https://drive.google.com/uc?export=view&id=1hU7tRhHMifrkOAVSgiwgyEH97iz34K1o",
                        "acc_type": acc_type,
                        "acc_no": acc_num,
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
