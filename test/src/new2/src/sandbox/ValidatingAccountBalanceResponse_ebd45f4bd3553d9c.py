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
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_abort
    global slot_row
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
                    acc_num = x.get("AccountIdentifier")   
                    acc_num = acc_num[:3] + "-" + acc_num[3:6]+"-"+acc_num[6:8]+"XXXXX-"+ acc_num[-2:]
                    acc_type = ""
                    if x.get("AccountClass").startswith('SA'):
                        acc_type = "Savings"
                        slot_abort = "no"
                    elif x.get("AccountClass").startswith('CA'):
                        acc_type = "Current"
                        slot_abort = "no"
                    else:
                        continue
                    slot_row.append({
                            "logo": MINIO_URL_INTERNAL+"/files/picsum_assets/accounts.png",
                            "acc_type": acc_type,
                            "acc_no": acc_num,
                            "currency": x.get("Currency"),
                            "balance": f'{float(x.get("AvailableBalance")):,.2f}'
                                })
        elif get_value_of(response_dict_bal,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_bal,"ErrorDescription")
            slot_txn_log_to_producer = log_stage("System Aborted","Get Account List API Invalid Response")
            #slot_final_status="System Aborted"
            
    except:
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
        # slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
        #slot_final_status="User Aborted"
        
    #slot_row = json.dumps(slot_row)
    #print("slot_row",slot_row)
    
