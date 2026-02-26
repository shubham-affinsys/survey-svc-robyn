def run():
    global slot_abort
    global slot_allow_non_uae_numbers
    global slot_allow_non_uae_numbers
    global slot_abort
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    slot_abort = "no"
    
    slot_allow_non_uae_numbers = get_env_or_default("ENV_3x1_ALLOW_NON_UAE_NUMBERS", "yes").lower()
    
    if slot_allow_non_uae_numbers != "yes":
        if channel_id[:3] != "971":
            slot_abort = "yes"
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Non UAE Mobile Number")
