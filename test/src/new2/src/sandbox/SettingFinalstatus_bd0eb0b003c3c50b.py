def run():
    global slot_txn_log_to_producer
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted","Amount Confirmation" + f" :  {slot_sia_initiation_channel}")
