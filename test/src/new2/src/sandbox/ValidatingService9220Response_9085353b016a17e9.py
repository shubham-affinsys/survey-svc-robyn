def run():
    global slot_abort
    global slot_Bypass_service_9220
    global slot_service_9220_response
    global slot_service_9220_response
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global channel_id
    global slot_txn_log_to_producer
    global channel_id
    global slot_txn_log_to_producer
    global slot_abort
    global channel_id
    global slot_statuscode
    global channel_id
    if slot_Bypass_service_9220 != "no":
        slot_service_9220_response = """<PerformStorePaymentResponse xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Digital/PerformStorePayment" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Digital/PerformStorePayment">
             <inp1:MessageResponseHeader>
                <ns3:ServiceId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">9220</ns3:ServiceId>
                <ns3:ServiceRequestorId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns3:ServiceRequestorId>
                <ns3:ServiceProviderId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">SOA</ns3:ServiceProviderId>
                <ns3:RequestID xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">12123123131233</ns3:RequestID>
                <ns3:TimeStamp xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">26092021</ns3:TimeStamp>
                <ns3:RequestLifeCycleStage xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns3:RequestLifeCycleStage>
                <ns3:MessageStatus xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns3:MessageStatus>
             </inp1:MessageResponseHeader>
             <inp1:MessageResponseBody>
                <inp1:StatusCode>000</inp1:StatusCode>
                <inp1:StatusDescription/>
             </inp1:MessageResponseBody>
          </PerformStorePaymentResponse>"""
    
    
    response_dict = replace_nulls(xml_to_dict(slot_service_9220_response))
    response_body = get_value_of(response_dict, "MessageResponseBody")
    
    slot_abort = "yes"
    
    try:
        if "FaultDetails" in response_body:
            slot_statuscode = get_element_from_dict(response_body, "ErrorCode")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"UAE PGS Perform Store Payment API Invalid Response ErrorCode - {slot_statuscode}")
    
        elif "StatusCode" in response_body:
            StatusCode = response_body["StatusCode"]
            if StatusCode != "000":
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"UAE PGS Perform Store Payment API Invalid Response StatusCode -  {StatusCode}")
            else:
                slot_abort = "no"
    
        else:
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"UAE PGS Perform Store Payment API Invalid Response")
    
    except Exception as e:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"UAE PGS Perform Store Payment API Invalid Response")
