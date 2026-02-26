def run():
    global slot_valid_session
    global channel_id
    global channel_code
    slot_valid_session = "yes"
    
    publish_user_type("ETB",channel_id,channel_code)
    
    # slot_txn_log_to_producer = log_stage("Final Response","Subscription","ETB Subscribed")
