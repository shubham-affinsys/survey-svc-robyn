def run():
    global slot_bypass_lead_creation
    global slot_abort
    global slot_lead_creation_request
    global slot_msg
    global slot_txn_log_to_producer
    global slot_lead_creation_response
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    if slot_bypass_lead_creation:
        slot_lead_creation_request = """
        <CreateLeadResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Relationship/V1/CreateLead" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Relationship/V1/CreateLead">
    	 <ns1:MessageResponseHeader>
    		<ns0:ServiceId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6306</ns0:ServiceId>
    		<ns0:ServiceRequestorId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WEB</ns0:ServiceRequestorId>
    		<ns0:ServiceProviderId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WEBSITE</ns0:ServiceProviderId>
    		<ns0:RequestID xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">OK9QVEPJJHITPHG4</ns0:RequestID>
    		<ns0:TimeStamp xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20210113</ns0:TimeStamp>
    		<ns0:RequestLifeCycleStage xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns0:RequestLifeCycleStage>
    		<ns0:MessageStatus xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns0:MessageStatus>
    	 </ns1:MessageResponseHeader>
    	 <ns1:MessageResponseBody>
    		<ns1:CreateLeadRespDetails>
    		   <ns1:SuccessFlag>false</ns1:SuccessFlag>
    		   <ns1:OperationException>false</ns1:OperationException>
    		   <ns1:ErrorDescription>exception :  Lead With Mobile No : 0501234567, And Product Name : non-resident. Is already Exist.,CoorelationId:OK9QVEPJJHITPHG4</ns1:ErrorDescription>
    		</ns1:CreateLeadRespDetails>
    	 </ns1:MessageResponseBody>
      </CreateLeadResponse>
        """
    
    
    response_dict = replace_nulls(xml_to_dict(slot_lead_creation_response))
    
    
    slot_abort = "yes"
    
    if get_value_of(response_dict, "MessageResponseBody").get("CreateLeadRespDetails"):
    
        success_flag = get_value_of(response_dict, "CreateLeadRespDetails").get(
            "SuccessFlag"
        )
        operation_exception = get_value_of(response_dict, "CreateLeadRespDetails").get(
            "OperationException"
        )
        if success_flag == "true":
            if operation_exception == "true":
                slot_abort = "no"
    
            else:
                slot_msg = "Unable to process your request. Please try after some time."
                slot_txn_log_to_producer = log_stage(
                    "Final Response",
                    "System Aborted",
                    f"Invalid API response OperationException is {operation_exception}",
                )
    
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "System Aborted",
                f"Invalid API response SuccessFlag is {success_flag}",
            )
    
    # API gave fail response - Fail
    else:
        slot_msg = "Unable to process your request. Please try after some time."
    
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Invalid Lead Creation API response",
        )
    
