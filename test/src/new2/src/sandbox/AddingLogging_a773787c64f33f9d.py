def run():
    global slot_optin_choice
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    if slot_optin_choice == "optin":
        #slot_final_log_to_producer = log_stage("Final Response","Optin Update API Failed")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optin Update API Failed")
    else:
        #slot_final_log_to_producer = log_stage("Final Response","Optout Update API Failed")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optout Update API Failed")
        
