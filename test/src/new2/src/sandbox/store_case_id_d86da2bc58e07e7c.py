def run():
    global channel_id
    global slot_ll_transaction_code
    global slot_create_case_id
    global slot_issued_to
    global slot_dedupe_attrs
    from datetime import datetime,timedelta
    save_sr_case(
        channel_id,
        "liability_letter",
        str(slot_ll_transaction_code),
        str(slot_create_case_id),
        "open",
        attributes = {
            "issued_to":slot_issued_to,
            **slot_dedupe_attrs
        }
    )
    
