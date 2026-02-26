def run():
    global slot_abort
    global channel_id
    global slot_abort
    global slot_duplicate_request_id
    existing_data = fetch_sr_cases(channel_id,"no_liability_letter")
    
    slot_abort = "no"
    
    if existing_data:
        slot_abort = "yes"
        
        if isinstance(existing_data,list):
            existing_data = existing_data[0]
        
        slot_duplicate_request_id = existing_data.get("case_id")
    
