def run():
    global slot_abort
    global slot_existing_service_request
    global slot_dedupe_attrs
    global slot_abort
    global slot_duplicate_request_id
    slot_abort = "no"
    
    for case in slot_existing_service_request:
        if case.get("attributes").get("issued_to") == "financial_institutions":
            slot_abort = "yes"
            slot_duplicate_request_id = case.get("case_id")
            break
    
    slot_dedupe_attrs = {}
