def run():
    global channel_id
    global slot_nll_transCode
    global slot_create_case_id
    from datetime import datetime,timedelta
    save_sr_case(
        channel_id,
        "no_liability_letter",
        slot_nll_transCode,
        str(slot_create_case_id),
        "open",
    )
    
