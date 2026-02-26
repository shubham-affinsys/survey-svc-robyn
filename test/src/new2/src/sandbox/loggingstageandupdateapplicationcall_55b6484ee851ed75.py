def run():
    global channel_id
    global slot_update_application_request_id
    # slot_txn_log_to_producer = log_stage(
    #    channel_id, "Goal Completed", "FEES_CHARGES_COLL", "PAYMENT_INITIATED"
    # )
    log_application_update_call_3x1(
        channel_id,
        "FEES_CHARGES_COLL",
        "PAYMENT_INITIATED",
        "Completed",
        slot_update_application_request_id,
    )
    
