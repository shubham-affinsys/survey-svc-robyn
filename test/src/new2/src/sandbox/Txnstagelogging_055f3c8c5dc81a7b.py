def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_payment_processed
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","UAE PGS Callback Invalid Status Code - " + str(slot_payment_processed))
