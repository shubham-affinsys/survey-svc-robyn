def run():
    global slot_bypass_1438
    global slot_max_eligible_amount
    global slot_max_eligible_amount_picsum
    global slot_logo
    global slot_employer_id
    global slot_employer_name
    global slot_abort
    global slot_msg
    global slot_NationId
    global slot_FirstName
    global slot_MiddleName
    global slot_LastName
    global slot_my_offer_res
    global slot_my_offer_res
    global slot_NationId
    global slot_msg
    global slot_status_code
    global slot_txn_log_to_producer
    global slot_my_offer_res
    global slot_abort
    global slot_abort
    global channel_id
    global slot_FirstName
    global slot_MiddleName
    global slot_LastName
    global slot_status_code
    if slot_bypass_1438:
        slot_my_offer_res ="""
        <soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/PreFetchService</wsa:Action>
            <wsa:MessageID>urn:a79fcfcb-6d7a-11ee-89d4-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0061zT1xihoDg^T_I9h8if00FExc0000Ai
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">519841888
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">24489507
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000Oh1M95EDg^T_I9w0yf1_BJWE0004l9
                    </instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10977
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
            <PreFetchDetailsResponse
                xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                xmlns:fn="http://www.w3.org/2005/xpath-functions"
                xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java"
                xmlns:ns28="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation"
                xmlns:pre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService">
                <pre:MessageResponseHeader>
                    <ns8:ServiceId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1438
                    </ns8:ServiceId>
                    <ns8:ServiceRequestorId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
                    </ns8:ServiceRequestorId>
                    <ns8:ServiceProviderId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
                    </ns8:ServiceProviderId>
                    <ns8:RequestID
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1697608405076
                    </ns8:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    </Language>
                    <ns8:TimeStamp
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20231018
                    </ns8:TimeStamp>
                    <ns8:RequestLifeCycleStage
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
                    </ns8:RequestLifeCycleStage>
                    <ns8:MessageStatus
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
                    </ns8:MessageStatus>
                </pre:MessageResponseHeader>
                <pre:MessageResponseBody>
                    <pre:ReturnCodeDetails>
                        <pre:StatusCode>GTW00000000</pre:StatusCode>
                        <pre:StatusDesc>Success</pre:StatusDesc>
                    </pre:ReturnCodeDetails>
                    <pre:IsGCCNational>Y</pre:IsGCCNational>
                    <pre:GetOfferDetails>
                        <pre:OfferInformation>
                            <pre:OfferType>CARDSTL</pre:OfferType>
                            <pre:OfferDescription>CARD SALARY TRANSFER LETTER</pre:OfferDescription>
                            <pre:RField1>20230927</pre:RField1>
                            <pre:RField2>27185</pre:RField2>
                            <pre:RField3>6</pre:RField3>
                            <pre:RField4>20000</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>36</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>HASSAN AL RIYAMI ADVOCATES &amp; LEGAL</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC>HASSAN AL RIYAMI ADVOCATES &amp; LEGAL</pre:STMTEMPLOYER_DESC>
                        </pre:OfferInformation>
                        <pre:OfferInformation>
                            <pre:OfferType>PF-STL</pre:OfferType>
                            <pre:OfferDescription>PF SALARY TRANSFER LETTER</pre:OfferDescription>
                            <pre:RField1>20230926</pre:RField1>
                            <pre:RField2>85000</pre:RField2>
                            <pre:RField3>7</pre:RField3>
                            <pre:RField4>1700000</pre:RField4>
                            <pre:RField5>Y</pre:RField5>
                            <pre:EMPLOYER_CODE/>
                            <pre:EMPLOYER_DESC/>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC>HASSAN AL RIYAMI ADVOCATES &amp; LEGAL</pre:STMTEMPLOYER_DESC>
                        </pre:OfferInformation>
                        <pre:ExclusionFlag>N</pre:ExclusionFlag>
                        <pre:RemindLaterFlag>N</pre:RemindLaterFlag>
                    </pre:GetOfferDetails>
                    <ns14:CustomerRecord
                        xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
                        <ns64:CustomerInformation
                            xmlns:ns64="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
                            xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation"
                            xmlns:ns53="http://xmlns.oracle.com/CustomerServiceApplication/GetCustomerInformationServiceComposite/GetCustomerInformationBpel"
                            xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                            xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
                            xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/"
                            xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/CoreBankingDataServiceComposite/CoreBankingDataServiceBpel"
                            xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
                            <ns64:CustomerId>1239185</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>mouli</ns55:LastName>
                                    <ns55:FirstName>chandra</ns55:FirstName>
                                    <ns55:MiddleName>reddy</ns55:MiddleName>
                                    <ns55:FullName>chandra reddy mouli</ns55:FullName>
                                    <ns55:FamilyName>JRDQMBWUPMXDIW</ns55:FamilyName>
                                    <ns55:LegalName>chandra reddy mouli</ns55:LegalName>
                                    <ns55:ShortName1>RIDYRPVLFTQYIOE</ns55:ShortName1>
                                    <ns55:ShortName2>YASRBRROMYDWNSA</ns55:ShortName2>
                                    <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns55:PersonName>
                                    <ns55:LastName>DZGQQUKMW</ns55:LastName>
                                    <ns55:FirstName>EQVBC</ns55:FirstName>
                                    <ns55:MiddleName>ZOWKOULOE</ns55:MiddleName>
                                    <ns55:FamilyName>HUZJGSMMPKYBBW</ns55:FamilyName>
                                    <ns55:InLanguage>ARABIC</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber>
                                        <ns66:Phone>T1239185</ns66:Phone>
                                    </ns66:PhoneNumber>
                                    <ns62:PostalAddress
                                        xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                        <ns62:AddressLine>
                                            <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                            <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                            <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        </ns62:AddressLine>
                                        <ns62:Country>AE</ns62:Country>
                                    </ns62:PostalAddress>
                                    <ns66:FaxNumbers>
                                        <ns66:FaxNumber>F1239185</ns66:FaxNumber>
                                    </ns66:FaxNumbers>
                                    <ns66:EMailIAddresses>
                                        <ns66:EMailAddress/>
                                    </ns66:EMailIAddresses>
                                    <ns66:MobileNumbers>
                                        <ns66:MobileNumber>0507704377</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19800101</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:MaritalStatus>M</ns55:MaritalStatus>
                                <ns55:DependentInformation>
                                    <ns55:Dependents/>
                                </ns55:DependentInformation>
                                <ns55:Passport>
                                    <ns55:PassportNumber>Z1239185</ns55:PassportNumber>
                                    <ns55:IssueDate>20210530</ns55:IssueDate>
                                    <ns55:ExpireDate>20270530</ns55:ExpireDate>
                                    <ns62:PostalAddress
                                        xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                        <ns62:AddressLine>
                                            <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                            <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                            <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        </ns62:AddressLine>
                                        <ns62:Country>AE</ns62:Country>
                                    </ns62:PostalAddress>
                                </ns55:Passport>
                                <ns55:NationId>784199345687323</ns55:NationId>
                                <ns55:NationIdExpiryDate>13-JUN-2025</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>KXXNCGZTGYOJKOA</ns55:IdentSerialNum>
                                    <ns55:IDName>NATIONAL-ID</ns55:IDName>
                                </ns55:GovtIssuedID>
                                <ns55:Languages>
                                    <ns55:PrimaryLanguage>ENG</ns55:PrimaryLanguage>
                                </ns55:Languages>
                                <ns55:Nationality>AE</ns55:Nationality>
                                <ns55:ExpatCountry>
                                    <ns55:CountryName>AE</ns55:CountryName>
                                </ns55:ExpatCountry>
                                <ns55:IsAlive>N</ns55:IsAlive>
                                <ns55:IsMinor>N</ns55:IsMinor>
                                <ns55:VisaDetails>
                                    <ns55:VisaDetail>
                                        <ns55:VisaNo>784198249653688</ns55:VisaNo>
                                        <ns55:VisaExpDate>30-MAY-2025</ns55:VisaExpDate>
                                        <ns55:VisaIssueDate>25-OCT-2017</ns55:VisaIssueDate>
                                    </ns55:VisaDetail>
                                </ns55:VisaDetails>
                            </ns55:PersonInformation>
                            <ns60:CorporateInformation
                                xmlns:ns60="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation">
                                <ns60:CorporateName>
                                    <ns60:Name>VSXYZABCMNT</ns60:Name>
                                    <ns60:Language>ENGLISH</ns60:Language>
                                </ns60:CorporateName>
                                <ns60:CorporateName>
                                    <ns60:Name>VSXYZABCMNT</ns60:Name>
                                    <ns60:Language>ARABIC</ns60:Language>
                                </ns60:CorporateName>
                                <ns60:OriginCountry>AE</ns60:OriginCountry>
                                <ns60:CorporateGroupName>
                                    <ns60:Language>ENGLISH</ns60:Language>
                                </ns60:CorporateGroupName>
                                <ns60:CorporateGroupName>
                                    <ns60:Language>ARABIC</ns60:Language>
                                </ns60:CorporateGroupName>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                    </ns62:AddressLine>
                                    <ns62:Country>AE</ns62:Country>
                                    <ns62:CustomAttributes>AE</ns62:CustomAttributes>
                                </ns62:PostalAddress>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber/>
                                    <ns66:FaxNumbers/>
                                </ns66:ContactInformation>
                                <ns60:TradeLicenceDetails>
                                    <ns60:TradeLicenceNumber>VSXYZABCMNT</ns60:TradeLicenceNumber>
                                </ns60:TradeLicenceDetails>
                                <ns60:IssuerDetails/>
                                <ns60:IssuerLimits>
                                    <ns60:IssuerLimit/>
                                </ns60:IssuerLimits>
                            </ns60:CorporateInformation>
                            <ns62:PostalAddress
                                xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                <ns62:AddressLine>
                                    <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                    <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                    <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                    <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                </ns62:AddressLine>
                                <ns62:Country>AE</ns62:Country>
                            </ns62:PostalAddress>
                            <ns64:CustomerType>I</ns64:CustomerType>
                            <ns64:CustomerSegment>NORMAL</ns64:CustomerSegment>
                            <ns57:CustomerStatus
                                xmlns:ns57="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus">
                                <ns57:CustStatusCode>R</ns57:CustStatusCode>
                                <ns57:StatusDescription>O</ns57:StatusDescription>
                            </ns57:CustomerStatus>
                            <ns64:CIFDetails>
                                <ns64:OpenDate>20180102</ns64:OpenDate>
                                <ns64:LocalBranch>020</ns64:LocalBranch>
                                <ns64:CIFOtherInfo/>
                                <ns64:UtilitiesProvided>
                                    <ns64:UtilityProvidedFlag>N</ns64:UtilityProvidedFlag>
                                </ns64:UtilitiesProvided>
                                <ns64:IsAdvised>N</ns64:IsAdvised>
                            </ns64:CIFDetails>
                            <ns64:PreferredMedia>MAIL</ns64:PreferredMedia>
                            <ns64:Joint>S</ns64:Joint>
                            <ns64:IsFrozen>N</ns64:IsFrozen>
                            <ns64:AMLDetails>
                                <ns64:AMLFlag/>
                            </ns64:AMLDetails>
                            <ns64:VIPCode>RETAIL</ns64:VIPCode>
                            <ns64:MailResponseRequired>N</ns64:MailResponseRequired>
                            <ns64:CheckDigitValueRequired>N</ns64:CheckDigitValueRequired>
                            <ns64:WhereUnknown>N</ns64:WhereUnknown>
                            <ns64:CustomerCategory>RETAIL</ns64:CustomerCategory>
                            <ns64:CustomerProfileInformation>
                                <ns64:EmploymentStatus>F</ns64:EmploymentStatus>
                                <ns64:CurrentEmployerInfo>
                                    <ns64:Designation/>
                                    <ns64:OfficialContactInformation>
                                        <ns66:PhoneNumber
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                            <ns66:Phone>12345</ns66:Phone>
                                        </ns66:PhoneNumber>
                                        <ns62:PostalAddress
                                            xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                            <ns62:AddressLine>
                                                <ns62:AddressLine1>abu dhabi airport st hilton  cabital grang building ground floor</ns62:AddressLine1>
                                            </ns62:AddressLine>
                                        </ns62:PostalAddress>
                                        <ns66:FaxNumbers
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"/>
                                            <ns66:EMailIAddresses
                                                xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                                <ns66:EMailAddress/>
                                            </ns66:EMailIAddresses>
                                        </ns64:OfficialContactInformation>
                                        <ns64:SalaryDetails>
                                            <ns64:MonthlySalary>27185</ns64:MonthlySalary>
                                            <ns64:Salary>27185</ns64:Salary>
                                        </ns64:SalaryDetails>
                                    </ns64:CurrentEmployerInfo>
                                    <ns64:PreviousEmployersDetails>
                                        <ns64:PreviousEmployerDetails>
                                            <ns64:Designation/>
                                        </ns64:PreviousEmployerDetails>
                                    </ns64:PreviousEmployersDetails>
                                </ns64:CustomerProfileInformation>
                                <ns64:ChannelAccessFlags>
                                    <ns64:Channel>
                                        <ns64:ChannelName>SMS</ns64:ChannelName>
                                        <ns64:EnableFlag>N</ns64:EnableFlag>
                                    </ns64:Channel>
                                    <ns64:Channel>
                                        <ns64:ChannelName>Internet</ns64:ChannelName>
                                        <ns64:EnableFlag>Y</ns64:EnableFlag>
                                    </ns64:Channel>
                                    <ns64:Channel>
                                        <ns64:ChannelName>Mobile</ns64:ChannelName>
                                        <ns64:EnableFlag>Y</ns64:EnableFlag>
                                    </ns64:Channel>
                                    <ns64:Channel>
                                        <ns64:ChannelName>Phone</ns64:ChannelName>
                                        <ns64:EnableFlag>Y</ns64:EnableFlag>
                                    </ns64:Channel>
                                </ns64:ChannelAccessFlags>
                                <ns64:TaxInfo/>
                                <ns64:OverLimitDetails>
                                    <ns64:OverLimitAmount>0</ns64:OverLimitAmount>
                                </ns64:OverLimitDetails>
                                <ns64:CustomerLiabilities>
                                    <ns64:CustomerLiability>
                                        <ns64:LiabilityId>1239185</ns64:LiabilityId>
                                        <ns64:LiabilityAmount>-18535</ns64:LiabilityAmount>
                                        <ns64:LiabilityCurrency>AED</ns64:LiabilityCurrency>
                                        <ns64:CleanRisk>0</ns64:CleanRisk>
                                        <ns64:LiabilityBranch>020</ns64:LiabilityBranch>
                                        <ns64:LiabilityNode>TRNCB</ns64:LiabilityNode>
                                    </ns64:CustomerLiability>
                                </ns64:CustomerLiabilities>
                                <ns64:CasCust>N</ns64:CasCust>
                                <ns64:CustomerMiscellaneous>
                                    <ns64:LinkReference>I</ns64:LinkReference>
                                    <ns64:CustomerData>
                                        <ns64:Data>
                                            <ns64:Value>22256</ns64:Value>
                                        </ns64:Data>
                                    </ns64:CustomerData>
                                    <ns64:CompData>
                                        <ns64:Data>
                                            <ns64:Value>0001RBBRB</ns64:Value>
                                        </ns64:Data>
                                    </ns64:CompData>
                                </ns64:CustomerMiscellaneous>
                            </ns64:CustomerInformation>
                        </ns14:CustomerRecord>
                    </pre:MessageResponseBody>
                </PreFetchDetailsResponse>
            </env:Body>
        </soapenv:Envelope>
    """
        
    import json
    import base64
    
    def card_cardSTL_menu_filter(offer:list):
        """
        This function to be used only for card and cardstl offers.
        """
        
        #Filter out card offers
        print(offer)
        offer = dict({
            x.get("OfferType"):x for x in offer
        })
        
        if temp:=offer.get("CARDS"):
            return temp
        
        elif temp:=offer.get("CARDSTL"):
            return temp
            
        return {}
    
    
    response_pre_fetch_offer_details = replace_nulls(xml_to_dict(slot_my_offer_res))
    slot_max_eligible_amount = ""
    slot_max_eligible_amount_picsum = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/CC_STL_WELCOME.png"
    slot_employer_id = ""
    slot_employer_name = ""
    slot_abort = "yes"
    slot_msg = ""
    slot_NationId = ""
    slot_FirstName = ""
    slot_MiddleName = ""
    slot_LastName = ""
    
    print("slot_my_offer_res",slot_my_offer_res)
    
    # API Success case
    if get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") in ["GTW00000000","GTWSTL00023"]:
        temp = get_value_of(response_pre_fetch_offer_details, "OfferInformation") if type(get_value_of(response_pre_fetch_offer_details, "OfferInformation")) == list else [get_value_of(response_pre_fetch_offer_details, "OfferInformation")]
        slot_NationId = get_value_of(response_pre_fetch_offer_details,"NationId")
        personName_list = get_value_of(response_pre_fetch_offer_details,"PersonName") if isinstance(get_value_of(response_pre_fetch_offer_details,"PersonName"),list) else [get_value_of(response_pre_fetch_offer_details,"PersonName")]
        
        for personName in personName_list:
            if personName.get("InLanguage") and personName.get("InLanguage") == "ENGLISH":
                slot_FirstName = personName.get("FirstName","")
                slot_MiddleName = personName.get("MiddleName","")
                slot_LastName = personName.get("LastName","")
        
        
        
        credit_card_offer = []
            
        for x in temp:
            if x.get("OfferType") in ["CARDS"]:
                credit_card_offer.append(x)
            
            # If cards offer was found
        if credit_card_offer:
            slot_abort = "cc"
            
                
        else:
            slot_abort = "no"
            
        
    # API gave fail response - Fail 
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        
        slot_status_code = str(get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Pre Fetch Service API Invalid Response StatusCode - {slot_status_code}")
    
    
