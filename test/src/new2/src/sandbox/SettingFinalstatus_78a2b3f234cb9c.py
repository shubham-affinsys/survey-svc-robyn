def run():
    global slot_txn_log_to_producer
    global slot_final_status
    global channel_id
    global slot_final_status
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted","User Cancelled")
    if slot_final_status:
        pass
    else:
        slot_final_status = "User Aborted"
