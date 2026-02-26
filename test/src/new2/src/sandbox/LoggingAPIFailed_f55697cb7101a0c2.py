def run():
    global slot_txn_log_to_producer
    global slot_dedup_status
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Dedup Check API Failed")
    slot_dedup_status = "service_failed"
