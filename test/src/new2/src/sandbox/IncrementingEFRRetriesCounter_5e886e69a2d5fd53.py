def run():
    global slot_efr_retries_counter
    global slot_facematch_done
    global slot_efr_retries_counter
    global slot_efr_max_retries
    global slot_efr_allow_retry
    slot_efr_retries_counter += 1
    slot_facematch_done = None
    
    if slot_efr_retries_counter >= slot_efr_max_retries:
        slot_efr_allow_retry = "no"
