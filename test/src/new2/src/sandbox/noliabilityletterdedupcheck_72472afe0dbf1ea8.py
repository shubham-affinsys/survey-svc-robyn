def run():
    global slot_abort
    global slot_dedupe_attrs
    global slot_existing_service_request
    global slot_org_type
    global slot_org_type
    global slot_abort
    global slot_duplicate_request_id
    slot_abort = "no"
    
    slot_dedupe_attrs = {"org_type": slot_org_type}
    
    for case in slot_existing_service_request:
        if case.get("attributes").get("org_type") == slot_org_type:
            slot_abort = "yes"
            slot_duplicate_request_id = case.get("case_id")
            break
