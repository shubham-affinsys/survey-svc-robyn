def run():
    global slot_txn_log_to_producer
    global slot_proceed_form_status
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Affordability Image Generation API Failed")
    slot_proceed_form_status = "service_failed"
