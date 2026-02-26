def run():
    global slot_txn_log_to_producer
    global slot_active_form
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted","EFR Failure Form")
    slot_active_form = None
