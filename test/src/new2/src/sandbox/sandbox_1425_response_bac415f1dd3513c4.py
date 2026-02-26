def run():
    global slot_bypass_1425
    global slot_abort
    global slot_1425_response
    global slot_review_service_res
    global slot_abort
    global slot_msg
    if slot_bypass_1425:
        slot_1425_response = """
        <TransactionAuditResponse xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:aecb="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Transaction/TransactionAudit" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Transaction/TransactionAudit">
        <aecb:MessageResponseHeader>
            <ns7:ServiceId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1425</ns7:ServiceId>
            <ns7:ServiceRequestorId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns7:ServiceRequestorId>
            <ns7:ServiceProviderId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns7:ServiceProviderId>
            <ns7:RequestID xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000003768516</ns7:RequestID>
            <ns7:TimeStamp xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230213</ns7:TimeStamp>
            <ns7:RequestLifeCycleStage xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns7:RequestLifeCycleStage>
            <ns7:MessageStatus xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns7:MessageStatus>
        </aecb:MessageResponseHeader>
        <aecb:MessageResponseBody>
            <aecb:StatusCode>000</aecb:StatusCode>
            <aecb:StatusDescription>Success</aecb:StatusDescription>
        </aecb:MessageResponseBody>
        </TransactionAuditResponse>
        """
    
    slot_abort = "yes"
    response_1425=xml_to_dict(slot_review_service_res)
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "000":
        slot_abort = "no"
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        
    
