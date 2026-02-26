def run():
    global slot_abort
    global slot_row
    global slot_msg
    global slot_row
    global slot_acc_bal_response
    global slot_row
    global slot_abort
    global slot_msg
    global slot_msg
    global slot_final_status
    global slot_abort
    global slot_abort
    import json
    response_dict_bal=xml_to_dict(slot_acc_bal_response)
    #print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_row=[]
    slot_msg = ""
    try:
        if get_value_of(response_dict_bal,"AccountDetails").get("AccountDetail"):
            if type(get_value_of(response_dict_bal,"AccountDetail"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_bal,"AccountDetail"))
            else:
                temp=get_value_of(response_dict_bal,"AccountDetail")
            for x in temp:
                if x.get("RecordStatement")=="O":
                    slot_final_status = "Success"
                    if x.get("AccountClass").startswith('SA') or x.get("AccountClass").startswith('CA'):
                        slot_abort = "no"
                        break
                    else:
                        slot_abort = "yes"
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
    except:
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
    #slot_row = json.dumps(slot_row)
    #print("slot_row",slot_row)
    
