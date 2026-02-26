def run():
    global slot_bypass_1516
    global slot_response_1516
    global slot_response_1516
    global slot_abort
    global slot_logo
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_response_1516
    global channel_id
    global slot_response_1516
    global slot_response_1516
    global slot_statuscode
    # 1516 Response for Referal Case
    
    if slot_bypass_1516:
        slot_response_1516 = """
    <CompositeInstantCardIssueResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
    	xmlns:wsa="http://www.w3.org/2005/08/addressing"
    	xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"
    	xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
    	xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    	<MessageResponseHeader>
    		<ns3:ServiceId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1516
    		</ns3:ServiceId>
    		<ns3:ServiceRequestorId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA
    		</ns3:ServiceRequestorId>
    		<ns3:ServiceProviderId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
    		</ns3:ServiceProviderId>
    		<ns3:RequestID xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000000504969
    		</ns3:RequestID>
    		<Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    		</Language>
    		<ns3:TimeStamp xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220719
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
    
    CREDIT_CARDS_DESCRIPTION = {
        "DER": {
            "name": "Consumer Reward",
        },
    
        "DEP": {
            "name": "Consumer Platinum",
        },
    
        "EKP": {
            "name": "Emirates Skywards Platinum"
        },
    
        "EKI": {
            "name": "Emirates Skywards Infinite"
        },
    
        "EKS": {
            "name": "Emirates Skywards Signature"
        }
    }
    
    PRODUCT_CODE_IMAGE_MAPPING = {
        "DEP":"CP","DER":"CR","EKI":"EKI","EKP":"EKP","EKS":"EKS"
    }
    
    slot_response_1516 = replace_nulls(xml_to_dict(slot_response_1516))
        
    if get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode") == "0":
       slot_abort = "no"  
       
       # Picsum For Referal Case
       slot_logo = MINIO_URL_INTERNAL + "/files/picsum_assets/" + "CC_PA_IR_THANKYOU.png"
    
       
    
        
    else:
       slot_abort = "yes"
       slot_msg = "Unable to process your request. Please try after some time."
       
       slot_statuscode = get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode")
       slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"CC Confirm API Invalid Response StatusCode - {slot_statuscode}")
    
       
       
     
     
     
     
