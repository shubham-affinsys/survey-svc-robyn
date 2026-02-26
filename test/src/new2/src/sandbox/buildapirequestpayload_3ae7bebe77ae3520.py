def run():
    global slot_monthly_income
    global slot_description
    global slot_source
    global slot_lead_ref_id
    global slot_lead_creation_request
    global slot_monthly_income
    global slot_description
    global slot_product_name
    global slot_product_type
    global slot_first_name
    global slot_last_name
    global slot_company_name
    global slot_lead_creation_request
    global slot_monthly_income
    global slot_customer_type
    global slot_age
    global slot_mobile_number
    global slot_email
    global slot_source
    data = [
    {"id": "1", "title": "3,000 - 15,000"},
    {"id": "2", "title": "15,000 - 25,000"},
    {"id": "3", "title": "25,000 - 50,000"},
    {"id": "4", "title": "50,000 - 75,000"},
    {"id": "5", "title": "75,000+"},
    ]
    
    slot_monthly_income = dict(map(lambda x: (x.get("id"), x.get("title")), data)).get(
    slot_monthly_income
    )
    
    from datetime import datetime
    
    
    slot_description = (f"Language:English\nSection:Personal\nAnnual turnover: \nEarn per month in AED:{slot_monthly_income}")
    slot_source = "20"
    
    time_stamp = datetime.today().strftime("%Y%m%d")
    slot_lead_ref_id = req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    txt = f"""
    <ns1:CreateLeadRequest
    	xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Relationship/V1/CreateLead"
    	xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Relationship/V1/RelationshipData">
    	<ns1:MessageRequestHeader
    		xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    		<ns3:ServiceId>6306</ns3:ServiceId>
    		<ns3:ServiceRequestorId>DPA</ns3:ServiceRequestorId>
    		<ns3:ServiceProviderId>WEBSITE</ns3:ServiceProviderId>
    		<ns3:RequestID>{req_id}</ns3:RequestID>
    		<ns3:Language>Canonical</ns3:Language>
    		<ns3:TimeStamp>{time_stamp}</ns3:TimeStamp>
    		<ns3:RequestLifeCycleStage>RQST</ns3:RequestLifeCycleStage>
    		<ns3:MessageStatus>Y</ns3:MessageStatus>
    		<DigitalSignature />
    	</ns1:MessageRequestHeader>
    	<ns1:MessageRequestBody>
    		<ns1:CreateLeadReqDetails>
    			<ns2:RelationshipData>
    				<ns2:CustomerType>{slot_customer_type}</ns2:CustomerType>
    				<ns2:PersonalInformation>
    					<ns2:Name>
    						<ns2:FirstName>slot_first_name</ns2:FirstName>
    						<ns2:LastName>slot_last_name</ns2:LastName>
    					</ns2:Name>
    					<ns2:SalaryAmount></ns2:SalaryAmount>
    					<ns2:Age>{slot_age}</ns2:Age>
    					<ns2:ContactInformation>
    						<ns2:MobileNo>{slot_mobile_number}</ns2:MobileNo>
    						<ns2:ResidencePhoneNO />
    						<ns2:AlternateNumber />
    						<ns2:PreferredContactTime />
    						<ns2:EMailID>{slot_email}</ns2:EMailID>
    					</ns2:ContactInformation>
    				</ns2:PersonalInformation>
    				<ns2:CompanyName>slot_company_name</ns2:CompanyName>
    				<ns2:Emirate />
    				<ns2:Product>
    					<ns2:Name>slot_product_name</ns2:Name>
    					<ns2:Type>slot_product_type</ns2:Type>
    				</ns2:Product>
    			</ns2:RelationshipData>
    			<ns1:Description>slot_description</ns1:Description>
    			<ns1:Source>{slot_source}</ns1:Source>
    		</ns1:CreateLeadReqDetails>
    	</ns1:MessageRequestBody>
    </ns1:CreateLeadRequest>
    """
    
    xml = xml_preprocess(txt)
    xml = xml.replace("slot_description",slot_description)
    xml = xml.replace("slot_product_name",slot_product_name)
    xml = xml.replace("slot_product_type",slot_product_type)
    xml = xml.replace("slot_first_name",slot_first_name)
    xml = xml.replace("slot_last_name",slot_last_name)
    xml = xml.replace("slot_company_name",slot_company_name)
    
    
    
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    
    slot_lead_creation_request = str(DigitalSignatureClient3(xml, privkey))
    print("_------------------------>", slot_lead_creation_request)
