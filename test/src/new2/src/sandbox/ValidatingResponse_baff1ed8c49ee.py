def run():
    global slot_abort
    global slot_msg
    global slot_cr_date
    global slot_cr_amount
    global slot_logo
    global slot_cr_date_picsum
    global slot_acc_summary_response
    global slot_abort
    global slot_cr_date
    global slot_abort
    global slot_cr_amount
    global slot_cr_date
    global slot_ccy
    global slot_abort
    global slot_msg
    import json
    from datetime import datetime
    response_dict_stmt=xml_to_dict(slot_acc_summary_response)
    # print(json.dumps(response_dict_stmt, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_cr_date = ""
    slot_cr_amount = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/salary.png"
    if get_value_of(response_dict_stmt,"SalaryDetails").get("SalaryDetail"):
        slot_abort = "no"
        if get_value_of(response_dict_stmt,"SalaryDetail").get("TransactionCode") == "SLY":
            slot_abort = "no"
            # print("salary acc")
            temp = get_value_of(response_dict_stmt,"SalaryDetail")
            slot_cr_amount = customize_amount(temp["TransactionAmount"])
            slot_cr_date = str(datetime.strptime(str(temp["TransactionDate"]), "%Y%m%d").strftime("%d/%m/%Y"))
            slot_ccy = temp["Currency"]
        
        else:
            slot_abort: "no_sly"
        #slot_cr_amount = get_value_of(response_dict_stmt,"TransactionAmount")
        #slot_cr_date = get_value_of(response_dict_stmt,"TransactionDate") 
    
    elif get_value_of(response_dict_stmt,"FaultDetails").get("ErrorCode"):
        slot_msg = get_value_of(response_dict_stmt,"ErrorDescription")
    
    slot_cr_date_picsum = "Credited date: " + slot_cr_date
    
    # print("Credit last amount",slot_cr_amount)
    # print("Last date",slot_cr_date)
