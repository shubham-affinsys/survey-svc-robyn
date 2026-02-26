def run():
    global slot_otp_done
    global slot_subscribe_asked
    global slot_valid_session
    global slot_txn_log_to_producer
    global channel_id
    slot_otp_done = None
    slot_subscribe_asked = None
    slot_valid_session = None
    slot_txn_log_to_producer = log_stage("Final Response","Unsubscription","User unsubscribed")
