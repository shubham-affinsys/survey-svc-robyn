def run():
    global slot_txn_log_to_producer
    global channel_id
    global slot_update_application_request_id
    slot_txn_log_to_producer = log_stage(  "Final Response","Goal Completed", "RAO - DP_FEE_COLLECTED"
    )
    log_application_update_call_3x1(
        channel_id,
        "RAO",
        "DP_FEE_COLLECTED",
        "Completed",
        slot_update_application_request_id,
    )
