def run():
    global slot_txn_log_to_producer
    global slot_otp_done
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted","User Cancelled")
    slot_otp_done = None
