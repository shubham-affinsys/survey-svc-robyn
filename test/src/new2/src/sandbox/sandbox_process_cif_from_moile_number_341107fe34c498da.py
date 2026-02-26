def run():
    global slot_bypass_cif_from_mobile
    global slot_msg
    global slot_user_cif
    global slot_customer_type_core
    global slot_cust_exists
    global slot_debug
    global slot_abort
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_user_cif
    global slot_cust_exists
    global slot_customer_type_core
    global slot_debug
    global slot_abort
    global slot_txn_log_to_producer
    global slot_msg
    global slot_abort
    global slot_msg
    global slot_abort
    if slot_bypass_cif_from_mobile:
        slot_get_customer_info_response = """<soapenv:Envelope
    	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    	<env:Header
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<wsa:Action>http://xmlns.oracle.com/wsdl/CustomerService/GetCustomerInformation</wsa:Action>
    		<wsa:MessageID>urn:e426ddb3-5b69-11ee-84ed-0021f68ea719</wsa:MessageID>
    		<wsa:ReplyTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    			<wsa:ReferenceParameters>
    				<instra:tracking.ecid
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0061YZ7m^eeDg^T_I9k3yf00Dpgu000U2s
    				</instra:tracking.ecid>
    				<instra:tracking.FlowEventId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">509908720
    				</instra:tracking.FlowEventId>
    				<instra:tracking.FlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">24078857
    				</instra:tracking.FlowId>
    				<instra:tracking.CorrelationFlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OfAwvXUDg^T_I9w0yf1^wZWC000Lgm
    				</instra:tracking.CorrelationFlowId>
    				<instra:tracking.quiescing.SCAEntityId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">13023
    				</instra:tracking.quiescing.SCAEntityId>
    			</wsa:ReferenceParameters>
    		</wsa:ReplyTo>
    		<wsa:FaultTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    		</wsa:FaultTo>
    	</env:Header>
    	<env:Body
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<GetCustomerInformationResponse
    			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    			xmlns:ns153="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
    			xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation"
    			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
    			<ns54:MessageResponseHeader>
    				<ns59:ServiceId
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0342
    				</ns59:ServiceId>
    				<ns59:ServiceRequestorId
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    				</ns59:ServiceRequestorId>
    				<ns59:ServiceProviderId
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM
    				</ns59:ServiceProviderId>
    				<ns59:RequestID
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1695622080433
    				</ns59:RequestID>
    				<Language
    					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    				</Language>
    				<ns59:TimeStamp
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20120723
    				</ns59:TimeStamp>
    				<ns59:RequestLifeCycleStage
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    				</ns59:RequestLifeCycleStage>
    				<ns59:MessageStatus
    					xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    				</ns59:MessageStatus>
    			</ns54:MessageResponseHeader>
    			<ns54:MessageResponseBody>
    				<ns54:CustomersDetails>
    					<ns54:XRef>DPA1695622080433</ns54:XRef>
    					<ns54:TransactionFlag>S</ns54:TransactionFlag>
    					<ns64:CustomerInformation
    						xmlns:ns64="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
    						<ns64:CustomerId>8795819</ns64:CustomerId>
    						<ns55:PersonInformation
    							xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
    							<ns55:PersonName>
    								<ns55:LastName>Bhuvanesh</ns55:LastName>
    								<ns55:FirstName>M</ns55:FirstName>
    								<ns55:MiddleName>Elanchezhian</ns55:MiddleName>
    								<ns55:NickName>BLKPARR</ns55:NickName>
    								<ns55:InLanguage>ENGLISH</ns55:InLanguage>
    							</ns55:PersonName>
    							<ns55:PersonName>
    								<ns55:LastName>CEDGQYMFLRBGSAO</ns55:LastName>
    								<ns55:FirstName>FXVIJOLBEGCKJOR</ns55:FirstName>
    								<ns55:MiddleName>JPXTCVAUEFSXYOV</ns55:MiddleName>
    								<ns55:NickName>IMMAJAPJGAYGCRT</ns55:NickName>
    								<ns55:InLanguage>ARABIC</ns55:InLanguage>
    							</ns55:PersonName>
    							<ns68:ContactInformation
    								xmlns:ns68="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
    								<ns68:PhoneNumber>
    									<ns68:Phone>T8795819</ns68:Phone>
    								</ns68:PhoneNumber>
    								<ns62:PostalAddress
    									xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
    									<ns62:AddressLine>
    										<ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
    										<ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
    										<ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
    									</ns62:AddressLine>
    								</ns62:PostalAddress>
    								<ns68:EMailIAddresses>
    									<ns68:EMailAddress>
    										<ns68:Address>1538</ns68:Address>
    									</ns68:EMailAddress>
    									<ns68:EMailAddress>
    										<ns68:Address>SHARJAH</ns68:Address>
    									</ns68:EMailAddress>
    									<ns68:EMailAddress>
    										<ns68:Address>1522123</ns68:Address>
    									</ns68:EMailAddress>
    									<ns68:EMailAddress>
    										<ns68:Address>STREET</ns68:Address>
    									</ns68:EMailAddress>
    								</ns68:EMailIAddresses>
    								<ns68:MobileNumbers>
    									<ns68:MobileNumber>919943803916</ns68:MobileNumber>
    								</ns68:MobileNumbers>
    							</ns68:ContactInformation>
    							<ns55:Passport>
    								<ns55:PassportNumber>P8795819</ns55:PassportNumber>
    							</ns55:Passport>
    						</ns55:PersonInformation>
    						<ns64:LastUpdated>20210815</ns64:LastUpdated>
    						<ns64:CustomerType>I</ns64:CustomerType>
    						<ns64:OrganizationInformation>
    							<ns67:CompositeContactInfo
    								xmlns:ns67="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes">
    								<ns68:ContactInformation
    									xmlns:ns68="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
    									<ns68:PhoneNumber>
    										<ns68:Phone>XXXXXXX</ns68:Phone>
    									</ns68:PhoneNumber>
    								</ns68:ContactInformation>
    							</ns67:CompositeContactInfo>
    						</ns64:OrganizationInformation>
    						<ns64:CustomerCategory>MUMAYYAZ</ns64:CustomerCategory>
    						<ns64:ChannelAccessFlags>
    							<ns64:Channel>
    								<ns64:ChannelName>Phone</ns64:ChannelName>
    								<ns64:EnableFlag>Y</ns64:EnableFlag>
    							</ns64:Channel>
    							<ns64:Channel>
    								<ns64:ChannelName>SMS</ns64:ChannelName>
    								<ns64:EnableFlag>Y</ns64:EnableFlag>
    							</ns64:Channel>
    							<ns64:Channel>
    								<ns64:ChannelName>Internet</ns64:ChannelName>
    								<ns64:EnableFlag>N</ns64:EnableFlag>
    							</ns64:Channel>
    						</ns64:ChannelAccessFlags>
    					</ns64:CustomerInformation>
    					<ns54:AccountDetails>
    						<ns66:AccountInformation
    							xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
    							<ns66:AccountDetails>
    								<ns66:AccountDetail>
    									<ns66:AccountIdentifier>005580879581901</ns66:AccountIdentifier>
    									<ns66:AccountType>S</ns66:AccountType>
    									<ns66:AccountStatus>NNNNYNYC</ns66:AccountStatus>
    									<ns66:AccountStatus>NORM</ns66:AccountStatus>
    									<ns66:InternetBankingFlag>N</ns66:InternetBankingFlag>
    									<ns66:SMSBankingFlag>Y</ns66:SMSBankingFlag>
    									<ns66:IVRFlag>Y</ns66:IVRFlag>
    									<ns66:ESTMTFlag>N</ns66:ESTMTFlag>
    									<ns66:IBANAccountNumber>AE260240005580879581901</ns66:IBANAccountNumber>
    								</ns66:AccountDetail>
    							</ns66:AccountDetails>
    						</ns66:AccountInformation>
    						<ns66:AccountInformation
    							xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
    							<ns66:AccountDetails>
    								<ns66:AccountDetail>
    									<ns66:AccountIdentifier>005520879581901</ns66:AccountIdentifier>
    									<ns66:AccountType>U</ns66:AccountType>
    									<ns66:AccountStatus>NNNNNNYO</ns66:AccountStatus>
    									<ns66:AccountStatus>NORM</ns66:AccountStatus>
    									<ns66:InternetBankingFlag>N</ns66:InternetBankingFlag>
    									<ns66:SMSBankingFlag>Y</ns66:SMSBankingFlag>
    									<ns66:IVRFlag>Y</ns66:IVRFlag>
    									<ns66:ESTMTFlag>Y</ns66:ESTMTFlag>
    									<ns66:IBANAccountNumber>AE100240005520879581901</ns66:IBANAccountNumber>
    								</ns66:AccountDetail>
    							</ns66:AccountDetails>
    						</ns66:AccountInformation>
    						<ns66:AccountInformation
    							xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
    							<ns66:AccountDetails>
    								<ns66:AccountDetail>
    									<ns66:AccountIdentifier>005520879581902</ns66:AccountIdentifier>
    									<ns66:AccountType>U</ns66:AccountType>
    									<ns66:AccountStatus>NNNNYNYC</ns66:AccountStatus>
    									<ns66:AccountStatus>NORM</ns66:AccountStatus>
    									<ns66:InternetBankingFlag>N</ns66:InternetBankingFlag>
    									<ns66:SMSBankingFlag>Y</ns66:SMSBankingFlag>
    									<ns66:IVRFlag>Y</ns66:IVRFlag>
    									<ns66:ESTMTFlag>Y</ns66:ESTMTFlag>
    									<ns66:IBANAccountNumber>AE800240005520879581902</ns66:IBANAccountNumber>
    								</ns66:AccountDetail>
    							</ns66:AccountDetails>
    						</ns66:AccountInformation>
    					</ns54:AccountDetails>
    				</ns54:CustomersDetails>
    			</ns54:MessageResponseBody>
    		</GetCustomerInformationResponse>
    	</env:Body>
    </soapenv:Envelope>
    """
    
    
    response_dict=xml_to_dict(slot_get_customer_info_response)
    # print(json.dumps(response_dict, indent=4))
    
    slot_msg = ""
    slot_user_cif = ""
    slot_customer_type_core = "ntb"
    slot_cust_exists = "no"
    slot_debug = ""
    slot_abort = "yes"
    
    if get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "S":
        slot_user_cif = get_value_of(response_dict,"CustomerId")
        slot_cust_exists = "yes"
        slot_customer_type_core = "etb"
        slot_debug= "set"
        slot_abort = "no"
        slot_txn_log_to_producer = log_stage("Final Response","CIF Found Successful")
    
    elif get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "F":
        slot_msg = get_value_of(response_dict,"ErrorDescription")
        slot_abort = "no"
    
    
    
    if get_value_of(response_dict,"CustomersDetails").get("FaultDetails",{}).get("ErrorCode") == "IF-SMS-001":
        slot_msg = "Sorry, this service isn't available on WhatsApp for you right now.\n\nFor a smooth experience, please visit our mobile app or website for all your banking need"
        slot_abort = "yes"
