def run():
    global slot_bypass_submit_enr
    global slot_reference_number
    global slot_abort
    global slot_submit_enr_response
    global slot_msg
    global slot_txn_log_to_producer
    global slot_submit_enr_response
    global slot_reference_number
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_reference_number
    if slot_bypass_submit_enr:
        slot_submit_enr_response = """<EarlySettlementBookingResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/EarlySettlementBooking" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/EarlySettlementBooking">
       <inp1:MessageResponseHeader>
          <ns0:ServiceId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6319</ns0:ServiceId>
          <ns0:ServiceRequestorId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns0:ServiceRequestorId>
          <ns0:ServiceProviderId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns0:ServiceProviderId>
          <ns0:RequestID xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">EAD70E2413994EAA</ns0:RequestID>
          <ns0:RequestLifeCycleStage xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns0:RequestLifeCycleStage>
       </inp1:MessageResponseHeader>
       <inp1:MessageResponseBody>
          <inp1:StatusCode>0</inp1:StatusCode>
          <inp1:StatusDescription>000-EARLY SETTLEMENT SUCCESSFULL</inp1:StatusDescription>
       </inp1:MessageResponseBody>
    </EarlySettlementBookingResponse>"""
    
    
    slot_reference_number = ""
    slot_abort = "yes"
    
    
    submit_enr_response = replace_nulls(xml_to_dict(slot_submit_enr_response))
    
    
    if status_code := str(get_value_of(submit_enr_response, "StatusCode")) == "0":
        if slot_reference_number := str(get_value_of(submit_enr_response, "")):
            slot_abort = "no"
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "System Aborted",
                f"Submit Early Settlement API reference Number {slot_reference_number}",
            )
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Submit Early Settlement API Status Code {status_code}",
        )
    
