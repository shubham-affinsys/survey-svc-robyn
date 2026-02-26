def run():
    global slot_txn_log_to_producer
    global slot_optin_choice
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global channel_id
    if slot_optin_choice == "optin":
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","OptIn Inquiry API Failed")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","OptIn Inquiry API Failed")
    else:
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","OptOut Inquiry API Failed")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","OptOut Inquiry API Failed")
    
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted",None)
