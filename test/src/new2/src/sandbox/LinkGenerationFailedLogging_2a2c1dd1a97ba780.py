def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_callback_to_validate
    
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted", slot_callback_to_validate + " Link Generation API Failed")
