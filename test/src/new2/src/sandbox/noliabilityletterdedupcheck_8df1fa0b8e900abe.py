def run():
    global slot_existing_service_request
    global channel_id
    global slot_existing_service_request
    slot_existing_service_request = existing_data = fetch_sr_cases(
        channel_id, "liability_letter"
    )
    if not isinstance(existing_data,list):
        slot_existing_service_request = [existing_data]
    
