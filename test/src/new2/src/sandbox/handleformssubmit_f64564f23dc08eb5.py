def run():
    global slot_abort
    global slot_forms_response
    global slot_abort
    global slot_forms_response
    global slot_abort
    global slot_forms_response
    global slot_abort
    global slot_forms_response
    global slot_abort
    global slot_forms_response
    global slot_abort
    slot_abort = "no"
    
    
    if "otp_generation_failed" in slot_forms_response:
        slot_abort = "otp_generation_failed"
    
    if "user_blocked" in slot_forms_response:
        slot_abort = "user_blocked"
    
    if "service_failed" in slot_forms_response:
        slot_abort = "service_failed"
        
    if "user_blocked" in slot_forms_response:
        slot_abort = "user_blocked"
        
    if "dedup_customer" in slot_forms_response:
        slot_abort = "dedup_customer"
