def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_second_instance
    global slot_otp_done
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted",None)
    if "slot_second_instance" in locals() and slot_second_instance:
        slot_otp_done == "yes"
    
