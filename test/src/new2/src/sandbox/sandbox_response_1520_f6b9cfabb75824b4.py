def run():
    global slot_logo
    global slot_bypass_1520
    global slot_response_1520
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_response_1516
    # Picsum 
    slot_logo = MINIO_URL_INTERNAL + "/files/picsum_assets/" + "CC_PA_IR_THANKYOU.png"
    
    
    
    
    if slot_bypass_1520:
        slot_response_1520 = """
            
    <CompositeInstantCardIssueResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
    	xmlns:wsa="http://www.w3.org/2005/08/addressing"
    	xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"
    	xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
    	xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    	<MessageResponseHeader>
    		<ns3:ServiceId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1520
    		</ns3:ServiceId>
    		<ns3:ServiceRequestorId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW
    		</ns3:ServiceRequestorId>
    		<ns3:ServiceProviderId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
    		</ns3:ServiceProviderId>
    		<ns3:RequestID xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">2A864E19DBF143E0
    		</ns3:RequestID>
    		<Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    		</Language>
    		<ns3:TimeStamp xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220816
    		</ns3:TimeStamp>
    		<ns3:RequestLifeCycleStage xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    		</ns3:RequestLifeCycleStage>
    		<ns3:MessageStatus xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    		</ns3:MessageStatus>
    	</MessageResponseHeader>
    	<MessageResponseBody>
    		<ReturnCodeDetails>
    			<StatusCode>0</StatusCode>
    			<StatusDesc>SUCCESS</StatusDesc>
    		</ReturnCodeDetails>
    	</MessageResponseBody>
    </CompositeInstantCardIssueResponse>
        """
    
    
    
        
    if get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode") == "0":
       slot_abort = "no"
       
       
    
        
    else:
       slot_abort = "yes"
       slot_msg = "Unable to process your request. Please try after some time."
       slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF Confirm API Invalid Response")
     
