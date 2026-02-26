def run():
    global slot_bypass_1446
    global slot_msg
    global slot_abort
    global slot_logo
    global slot_contract_confirmation_response
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_contract_confirmation_response
    global channel_id
    if slot_bypass_1446:
        slot_contract_confirmation_response="""<PFPostTransferConfirmationResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
       <MessageResponseHeader>
          <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1446</ns1:ServiceId>
          <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns1:ServiceRequestorId>
          <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns1:ServiceProviderId>
          <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">A12820CF640D4C84</ns1:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220628</ns1:TimeStamp>
          <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
          <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <StatusCode>GTW00000000</StatusCode>
          <StatusDescription>Success</StatusDescription>
       </MessageResponseBody>
    </PFPostTransferConfirmationResponse>"""
    
    import json
    
    response_referral=replace_nulls(xml_to_dict(slot_contract_confirmation_response))
    slot_msg=""
    slot_abort="yes"
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/successfully_submitted_3x.png"
    
    if get_value_of(response_referral,"MessageResponseBody").get("StatusCode")=="GTW00000000":
        slot_abort="no"
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF STL Referral API Invalid Response")
