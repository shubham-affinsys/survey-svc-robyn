def run():
    global slot_abort
    global slot_service_request_list
    global slot_create_case_id
    global slot_requestInformation
    global slot_case_inquiry_response
    global slot_requestInformation
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_requestInformation
    global slot_requestInformation
    global slot_service_request_list
    global slot_msg
    global slot_txn_log_to_producer
    global slot_srs_type
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_service_request_list
    global slot_abort
    global slot_msg
    global slot_abort
    global channel_id
    global channel_id
    global slot_case_inquiry_response
    global slot_case_inquiry_response
    global slot_srs_type
    global slot_msg
    global slot_txn_log_to_producer
    global slot_statuscode
    global slot_requestInformation
    global slot_service_request_list
    global channel_id
    global slot_case_inquiry_response
    global slot_case_inquiry_response
    global slot_requestInformation
    global slot_requestInformation
    global slot_requestInformation
    slot_abort = "yes"
    slot_service_request_list = []
    
    
    if slot_case_inquiry_response.get("APIStatus",{}).get("statusCode") in ["S-0000000"]:
        slot_create_case_id = get_element_from_dict(slot_case_inquiry_response, "caseId")
        
        slot_requestInformation = slot_case_inquiry_response.get("Data",{}).get("requestInformation")
        
        if isinstance(slot_requestInformation,dict):
            slot_abort = "no"
            slot_service_request_list.append({
                "title":slot_requestInformation.get("title"),
                "case_id":slot_requestInformation.get("trackingReference").get("referenceNumber"),
                "creation_date":slot_requestInformation.get("trackingReference").get("caseCreationDate"),
                "status":slot_requestInformation.get("trackingReference").get("status"),
                })
        
        elif isinstance(slot_requestInformation,list):
            for sr in slot_requestInformation:
                slot_service_request_list.append({
                "title":sr.get("title"),
                "case_id":sr.get("trackingReference").get("referenceNumber"),
                "creation_date":sr.get("trackingReference").get("caseCreationDate"),
                "status":sr.get("trackingReference").get("status"),
                })
            
            if slot_service_request_list:
                slot_abort = "no"
            else:
                slot_msg = "Unable to process your request. Please try after some time."
                
                if slot_srs_type == "last_5_requests":
                    slot_msg = "⚠️ There are no service requests"
                    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed", "No service request found")
                
                slot_abort = "no_record_found"
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Invalid requestInformation tag from API")
    
    elif slot_case_inquiry_response.get("APIStatus",{}).get("statusCode") in ["F-0000001"]:
           
        if slot_srs_type == "last_5_requests":
            slot_msg = "⚠️ There are no service requests"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed", "No service request found")
        slot_abort = "no_record_found"
        
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(slot_case_inquiry_response.get("APIStatus").get("statusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Create Case API Invalid Response statusCode - {slot_statuscode}")
    
