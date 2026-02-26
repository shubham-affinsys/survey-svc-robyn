def run():
    global slot_txn_log_to_producer
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","ATM/CDM Dispute Create Case API Failed")
    account=None
    card=None
