def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_update_application_request_id
    slot_txn_log_to_producer = log_stage( "Final Response","Goal Completed", "DDE - DOC_UPLOAD_COMPLETED"
    )
    log_application_update_call_3x1(
        channel_id,
        "DDE",
        "DOC_UPLOAD_COMPLETED",
        "Completed",
        slot_update_application_request_id,
    )
