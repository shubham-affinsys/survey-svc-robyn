def run():
    global slot_current_date
    global slot_current_datetime
    global slot_cheque_required
    global slot_request_1520
    global slot_country
    global slot_cheque_required
    global slot_user_cif
    global slot_user_primary_lang
    global slot_country
    global slot_FinnOneAPSID
    global slot_name_on_card
    global slot_productcode
    global slot_user_credit_limit
    global slot_skywards_number
    global slot_rmn
    global slot_email
    global slot_code
    global slot_productcategory
    global slot_segment_type
    global slot_scheme_type
    global slot_payment_preference
    global slot_UAEResidentSince
    global slot_1449_rfield1
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    
    slot_cheque_required = "Y"
    
    if slot_country == "AE":
        slot_cheque_required = "N"
    
    payload_1520 = f"""
    <CompositeInstantCardIssueRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
    	xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    	xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
    	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    	<MessageRequestHeader>
    		<ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1520
    		</ServiceId>
    		<ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    		</ServiceRequestorId>
    		<ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
    		</ServiceProviderId>
    		<RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}
    		</RequestID>
    		<Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    		</Language>
    		<TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}
    		</TimeStamp>
    		<RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST
    		</RequestLifeCycleStage>
    		<MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    		</MessageStatus>
    		<DigitalSignature xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    		</DigitalSignature>
    	</MessageRequestHeader>
    	<MessageRequestBody>
    		<CustomerRecord xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
    			<CustomerIdentification xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification">
    				<CustomerLoginName></CustomerLoginName>
    				<CustomerLoginId></CustomerLoginId>
    			</CustomerIdentification>
    			<CustomerInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
    				<CustomerId>{slot_user_cif}</CustomerId>
    				<PersonInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
    					<NameAddressType>Billing</NameAddressType>
    					<PersonName/>
    					<Languages>
    						<PrimaryLanguage>{slot_user_primary_lang}</PrimaryLanguage>
    					</Languages>
    					<NationalityCode>{slot_country}</NationalityCode>
    				</PersonInformation>
    			</CustomerInformation>
    		</CustomerRecord>
    		<RequestDetails>
    			<ApplicationID>{slot_FinnOneAPSID}</ApplicationID>
    			<EmbossedName>{slot_name_on_card}</EmbossedName>
    			<CardProductCode>{slot_productcode}</CardProductCode>
    			<CardLimit>{slot_user_credit_limit}</CardLimit>
    			<EKSkywardNumber>{slot_skywards_number}</EKSkywardNumber>
    			<EKMobileNumber>{slot_rmn}</EKMobileNumber>
    			<EKEmailID>{slot_email}</EKEmailID>
    			<LOSProductID>{slot_code}</LOSProductID>
    			<ProductCategory>{slot_productcategory}</ProductCategory>
    			<SegmentType>{slot_segment_type}</SegmentType>
    			<SchemeType>{slot_scheme_type}</SchemeType>
    			<DebitPaymentOption>{slot_payment_preference}</DebitPaymentOption>
    			<BankCode>1</BankCode>
    			<DateOfJoining></DateOfJoining>
    			<UAEResidentSince>{slot_UAEResidentSince}</UAEResidentSince>
    			<Reserved2>{slot_1449_rfield1}</Reserved2>
    		</RequestDetails>
    		<ChannelIdentifier>7</ChannelIdentifier>
    		<ServiceCode>DPASYSTEM</ServiceCode>
    		<TransactionType>InstantCardIssuance</TransactionType>
    		<TransferType>I</TransferType>
    		<ChannelCode>DPA</ChannelCode>
    		<ChannelBranchCode>998</ChannelBranchCode>
    		<DirectSourcingAgentEmailID>crm3@dib.ae</DirectSourcingAgentEmailID>
    	</MessageRequestBody>
    </CompositeInstantCardIssueRequest>
    """
    
    
    
    
    payload_1520=xml_preprocess(payload_1520)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_request_1520=str(DigitalSignatureClient3(payload_1520,privkey))
