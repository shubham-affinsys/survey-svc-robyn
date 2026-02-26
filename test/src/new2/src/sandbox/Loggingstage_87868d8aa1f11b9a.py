def run():
    global slot_txn_log_to_producer
    global channel_id
    #slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Customer Information API Failed")
    
