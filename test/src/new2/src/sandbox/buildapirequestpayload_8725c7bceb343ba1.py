def run():
    global slot_submit_card_replace_request
    global slot_card_replacement_reason
    global slot_card_num
    global slot_user_cif
    # print("Debug msg",slot_debug)
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    time_stamp = datetime.today().strftime("%Y%m%d")
    
    txt = f"""
    <UpdateRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update" xmlns:cd="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
    	 <MessageRequestHeader>
    		<ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0712</ServiceId>
    		<ServiceType xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    		   <type>False</type>
    		</ServiceType>
    		<ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
    		<ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ServiceProviderId>
    		<RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
    		<Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
    		<TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
    		<RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
    		<MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
    		<DigitalSignature/>
    	 </MessageRequestHeader>
    	 <MessageRequestBody>
    		<RequestDetails>
    		   <SourceCode>DPASYSTEM</SourceCode>
    		   <DeliveryChoice>B</DeliveryChoice>
    		   <Reason>{slot_card_replacement_reason}</Reason>
    		   <cd:CardData>
    			  <cd:CardInformation>
    				 <cd:CardNumber>{slot_card_num}</cd:CardNumber>
    			  </cd:CardInformation>
    			  <cd:CIFNumber>{slot_user_cif}</cd:CIFNumber>
    			  <cd:RequestforReissue>1</cd:RequestforReissue>
    		   </cd:CardData>
    		</RequestDetails>
    	 </MessageRequestBody>
      </UpdateRequest>
    """
    
    xml = xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    
    slot_submit_card_replace_request = str(DigitalSignatureClient3(xml, privkey))
    # print("_------------------------>",slot_get_card_list_request)
    
