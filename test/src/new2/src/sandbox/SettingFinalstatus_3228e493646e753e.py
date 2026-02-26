def run():
    global slot_txn_log_to_producer
    global slot_abort
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted","Max Retries Exceeded")
    slot_abort = "yes"
