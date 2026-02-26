def run():
    global slot_existing_service_request
    global slot_abort
    global slot_existing_service_request
    global slot_txn_log_to_producer
    global channel_id
    global slot_existing_service_request
    global channel_id
    global slot_abort
    global slot_duplicate_request_id
    global slot_loan_details
    slot_existing_service_request = existing_data = fetch_sr_cases(
        channel_id, "finance_personal_early_settlement"
    )
    if not isinstance(existing_data,list):
        slot_existing_service_request = [existing_data]
    
    
    slot_abort = "no"
    
    for case in slot_existing_service_request:
        if case.get("attributes").get("loan_account_number") == str(slot_loan_details["acc_num"]):
            slot_abort = "yes"
            slot_duplicate_request_id = case.get("case_id")
            break
    
    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Duplicate Service Request Found")
