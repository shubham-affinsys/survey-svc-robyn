def run():
    global slot_aplication_num
    global slot_abort
    global slot_txn_id
    global slot_ipo_confirm_response
    global slot_abort
    global slot_abort
    global slot_aplication_num
    global slot_txn_id
    global slot_txn_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_id
    global slot_msg
    import json
    response_dict_ipo_confirm=xml_to_dict(slot_ipo_confirm_response)
    print(json.dumps(response_dict_ipo_confirm, indent=4))
    slot_aplication_num = ""
    slot_abort = "no"
    slot_txn_id = ""
    try:
        if get_value_of(response_dict_ipo_confirm,"return").get("status") == "0000":
            slot_abort = "no"
            slot_aplication_num = get_value_of(response_dict_ipo_confirm,"ninInfo").get("Subscription")
            slot_txn_id = get_value_of(response_dict_ipo_confirm,"TransactionID")
            slot_txn_id = "XXXXXX" + slot_txn_id[-3:]
            
        # elif get_value_of(response_dict_ipo_confirm,"return").get("status") == "0001":
        else:
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_ipo_confirm,"StatusDesc")
            if not isinstance(slot_msg,str):
                slot_msg = "Oops! cannot fetch details now. Please try after sometime."
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","IPO Confirm Subscription API Failed")
    
            
    except:
        slot_abort = "yes"
        slot_msg = "Currently we are upgrading our systems to serve you better and it will available soon. We apologize for any inconvenience caused."
        slot_txn_log_to_producer = log_stage("Final Response","User Aborted",None)
        
    print("slot_abort final api",slot_abort)
