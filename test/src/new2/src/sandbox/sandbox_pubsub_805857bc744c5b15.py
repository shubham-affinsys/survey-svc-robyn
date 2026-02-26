def run():
    global channel_id
    global channel_code
    publish_user_type("NTB",channel_id,channel_code)
    
    # slot_txn_log_to_producer = log_stage("Final Response","Subscription","NTB Subscribed")
