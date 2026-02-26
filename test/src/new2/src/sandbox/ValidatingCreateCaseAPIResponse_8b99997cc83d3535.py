def run():
    global slot_abort
    global slot_create_case_id
    global slot_create_case_id
    global slot_case_creation_response
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_create_case_id
    global slot_txn_log_to_producer
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global channel_id
    global slot_case_creation_response
    global channel_id
    global channel_id
    global slot_case_creation_response
    global slot_statuscode
    global slot_case_creation_response
    global slot_case_creation_response
    #slot_link = "https://istatementuat.dib.ae/Dtech.EFR.POC/?id=Zg1VKoxiXs5EqlgfGeUhAQ=="
    
    import json
    # slot_case_creation_response = json.loads(slot_case_creation_response)
    
    slot_abort = "yes"
    if slot_case_creation_response.get("APIStatus",{}).get("statusCode") in ["S-0000000"]:
        slot_create_case_id = get_element_from_dict(slot_case_creation_response, "refId")
        if slot_create_case_id:
            slot_abort = "no"
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "CaseID Is Empty In Create Case Response")
    
    elif slot_case_creation_response.get("APIStatus",{}).get("statusCode") in ["F-0000002"]:
        slot_abort = "duplicate_request"
        slot_create_case_id = get_element_from_dict(slot_case_creation_response, "refId")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Duplicate Case creation Request")
        
        
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(slot_case_creation_response.get("APIStatus").get("statusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Create Case API Invalid Response statusCode - {slot_statuscode}")
        # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Face-validate link API Invalid Response")
    
