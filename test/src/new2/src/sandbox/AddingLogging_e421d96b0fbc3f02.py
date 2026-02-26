def run():
    global slot_txn_log_to_producer
    global slot_is_otp_validated
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Validate OTP API Failed")
    slot_is_otp_validated = "failed"
    
