def run():
    global slot_msg
    global slot_user_cif
    global slot_cust_exists
    global slot_debug
    global slot_get_customer_info_response
    global slot_user_cif
    global slot_cust_exists
    global slot_debug
    global slot_txn_log_to_producer
    global channel_id
    global slot_msg
    response_dict=xml_to_dict(slot_get_customer_info_response)
    #print(json.dumps(response_dict, indent=4))
    
    slot_msg = ""
    slot_user_cif = ""
    slot_cust_exists = "no"
    slot_debug = ""
    if get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "S":
        slot_user_cif = get_value_of(response_dict,"CustomerId")
        slot_cust_exists = "yes"
        slot_debug= "set"
        slot_txn_log_to_producer = log_stage("Final Response","CIF Found Successful")
        
    elif get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "F":
        slot_msg = get_value_of(response_dict,"ErrorDescription")
    
