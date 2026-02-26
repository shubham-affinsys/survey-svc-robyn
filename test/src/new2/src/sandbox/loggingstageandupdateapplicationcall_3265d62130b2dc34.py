def run():
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_update_application_request_id
    slot_txn_log_to_producer = log_stage( "Goal Not Completed", "FEES_CHARGES_COLL", "PAYMENT_FAILED"
    )
    log_application_update_call_3x1(
        channel_id,
        "FEES_CHARGES_COLL",
        "PAYMENT_FAILED",
        "Completed",
        slot_update_application_request_id,
    )
    
