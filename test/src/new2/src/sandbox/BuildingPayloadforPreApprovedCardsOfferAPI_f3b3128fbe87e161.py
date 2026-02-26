def run():
    global slot_get_offer_request
    global slot_user_cif
    global slot_country
    global slot_CustomerSegment
    global slot_user_cif
    # print("Debug msg",slot_debug)
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #slot_user_cif = "8611246"
    
    
    pac_offers = f"""
    <PFPostTransferRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
    	xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    	xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
    	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    	<MessageRequestHeader>
    		<ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1419</ServiceId>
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
    		<PostTransferReqDetails>
    			<CustomerRecord xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
    				<CustomerInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
    					<CustomerId>{slot_user_cif}</CustomerId>
    					<PersonInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
    						<NameAddressType>Billing</NameAddressType>
    						<NationalityCode>{slot_country}</NationalityCode>
    					</PersonInformation>
    					<CustomerSegment>{slot_CustomerSegment}</CustomerSegment>
    				</CustomerInformation>
    			</CustomerRecord>
    			<ServiceCode>DPASYSTEM</ServiceCode>
    			<CustomerNumber>{slot_user_cif}</CustomerNumber>
    			<ProductType>ALL</ProductType>
    		</PostTransferReqDetails>
    	</MessageRequestBody>
    </PFPostTransferRequest>
    """
    
    xml=xml_preprocess(pac_offers)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_offer_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_offer_request)
