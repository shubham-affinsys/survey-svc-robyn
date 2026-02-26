def run():
    global slot_txn_log_to_producer
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Transaction Found")
    account=None
    card=None
