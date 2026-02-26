def run():
    global slot_abort
    global slot_msg
    global slot_acc_summary_response
    global slot_abort
    global slot_abort
    global slot_stl_account_found
    global slot_run_loop
    global slot_cr_amount
    global slot_ccy
    global slot_cr_date
    global slot_cr_date_picsum
    global slot_cr_date
    import json
    from datetime import datetime
    response_dict_stmt=xml_to_dict(slot_acc_summary_response)
    # print(json.dumps(response_dict_stmt, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    
    
    if get_value_of(response_dict_stmt,"SalaryDetails"):
        slot_abort = "no"
        if get_value_of(response_dict_stmt,"SalaryDetail").get("TransactionCode") == "SLY":
            slot_stl_account_found = "yes"
            slot_run_loop = "no"
            temp = get_value_of(response_dict_stmt,"SalaryDetail")
            slot_cr_amount = customize_amount(temp["TransactionAmount"])
            slot_ccy = temp["Currency"]
            slot_cr_date = str(datetime.strptime(str(temp["TransactionDate"]), "%Y%m%d").strftime("%d/%m/%Y"))
            slot_cr_date_picsum = "Credit date: " + slot_cr_date
            
    else:
        slot_abort = "no"
    
    
