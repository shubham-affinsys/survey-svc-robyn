def run():
    global slot_txn_log_to_producer
    global slot_get_customer_info_response
    global channel_id
    #slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Customer Information API Failed")
    slot_get_customer_info_response = None
