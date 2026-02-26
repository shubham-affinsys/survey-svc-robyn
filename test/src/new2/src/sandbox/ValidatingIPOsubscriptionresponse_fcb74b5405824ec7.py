def run():
    global slot_abort
    global slot_ipo_code
    global slot_ipo_active
    global slot_msg
    global slot_book_price
    global slot_min_amt
    global slot_max_amt
    global slot_amt_multiple
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_subscription_charges
    global slot_ipo_subs_response
    global slot_abort
    global slot_abort
    global slot_ipo_code
    global slot_book_price
    global slot_book_price_tt
    global slot_min_amt
    global slot_min_amt_tt
    global slot_max_amt
    global slot_max_amt_tt
    global slot_amt_multiple
    global slot_amt_multiple_tt
    global slot_start_date
    global slot_end_date
    global slot_current_date
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_subscription_charges
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_book_price
    global slot_min_amt
    global slot_max_amt
    global slot_amt_multiple
    global slot_ipo_active
    global slot_ipo_active
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_current_date
    global slot_end_date
    global slot_current_date
    global slot_start_date
    global channel_id
    global channel_id
    global channel_id
    import json
    from datetime import datetime
    response_dict_ipo_details=xml_to_dict(slot_ipo_subs_response)
    print(json.dumps(response_dict_ipo_details, indent=4))
    slot_abort = "yes"
    slot_ipo_code = ""
    slot_ipo_active = "no"
    slot_msg = ""
    slot_book_price = ""
    slot_min_amt = ""
    slot_max_amt = ""
    slot_amt_multiple = ""
    slot_lead_bank_code = ""
    slot_receiving_bank_code = ""
    slot_subscription_charges = ""
    
    try:
        if get_value_of(response_dict_ipo_details,"ListOfIPO"):
            type_temp_data = type(get_value_of(response_dict_ipo_details, "ListOfIPO"))
            if type_temp_data is list:
                response_dict_ipo_details = get_value_of(response_dict_ipo_details, "ListOfIPO")[-1]
            else:
                response_dict_ipo_details = get_value_of(response_dict_ipo_details, "ListOfIPO")
            slot_abort = "no"
            slot_ipo_code = get_value_of(response_dict_ipo_details,"ipoCode")
            slot_book_price = customize_amount(get_value_of(response_dict_ipo_details,"BookPrice"))
            slot_book_price_tt="AED"+" "+slot_book_price
            slot_min_amt = customize_amount(get_value_of(response_dict_ipo_details,"MinAmount"))
            slot_min_amt_tt="AED"+" "+slot_min_amt
            slot_max_amt = customize_amount(get_value_of(response_dict_ipo_details,"MaxAmount"))
            slot_max_amt_tt="AED"+" "+slot_max_amt
            slot_amt_multiple = customize_amount(get_value_of(response_dict_ipo_details,"AmountMultiples"))
            slot_amt_multiple_tt="AED"+" "+slot_amt_multiple
            slot_start_date = get_value_of(response_dict_ipo_details,"StartDate")
            slot_end_date = get_value_of(response_dict_ipo_details,"EndDate")
            slot_current_date = datetime.today().strftime("%d-%m-%Y")
            
            slot_lead_bank_code = get_value_of(response_dict_ipo_details,"LeadBankCode")
            slot_receiving_bank_code = get_value_of(response_dict_ipo_details,"ReceivingBankCode")
            slot_subscription_charges = get_value_of(response_dict_ipo_details,"SubscriptionCharges")
            
            if slot_current_date<=slot_end_date and slot_current_date>=slot_start_date:
                slot_ipo_active = "yes"
            else:
                slot_ipo_active = "no"
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Active IPO")
    
                
        elif get_value_of(response_dict_ipo_details,"errors").get("ErrorCode"):
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_ipo_details,"ErrorDescription")
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","IPO Subscription Details API Failed")
            
        else:
            slot_abort = "yes"
            slot_msg = "You don't have any active IPO"
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Active IPO")
            
    except:
        slot_abort = "yes"
        slot_msg = ""
        #slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
        slot_txn_log_to_producer = log_stage( "Final Response", "System Aborted",None)
    
    print("slot abort 12",slot_abort)    
