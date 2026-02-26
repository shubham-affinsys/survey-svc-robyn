def run():
    global slot_txn_log_to_producer
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response", "User Aborted", "Confirmation Step" + f" :  {slot_sia_initiation_channel}")
