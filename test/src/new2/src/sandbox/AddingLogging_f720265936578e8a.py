def run():
    global slot_txn_log_to_producer
    global channel_id
    
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Offer Image Generation API Failed" + f" :  {slot_sia_initiation_channel}")
