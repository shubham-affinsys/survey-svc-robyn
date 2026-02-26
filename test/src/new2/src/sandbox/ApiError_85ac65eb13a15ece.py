def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_callback_to_validate
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Error in " + slot_callback_to_validate)
