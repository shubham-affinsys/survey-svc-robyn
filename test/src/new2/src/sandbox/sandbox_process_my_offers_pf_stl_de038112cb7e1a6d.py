def run():
    global slot_bypass_1438
    global slot_max_eligible_amount
    global slot_max_eligible_amount_picsum
    global slot_logo
    global slot_employer_id
    global slot_employer_name
    global slot_is_employer_name
    global slot_abort
    global slot_msg
    global slot_NationId
    global slot_MonthlySalary
    global slot_my_offer_res
    global slot_my_offer_res
    global slot_NationId
    global slot_abort
    global slot_msg
    global slot_my_offer_res
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global channel_id
    global channel_id
    global channel_id
    global slot_MonthlySalary
    global slot_salary
    global slot_employer_id
    global slot_employer_name
    global slot_employer_name
    global slot_abort
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount_picsum
    global slot_terms_and_conditions
    global slot_user_offer_image_desc
    global slot_msg
    global slot_txn_log_to_producer
    global slot_employer_id
    global slot_is_employer_name
    global slot_max_eligible_amount
    global channel_id
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_MonthlySalary
    
    if slot_bypass_1438:
        slot_my_offer_res ="""
         <soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/PreFetchService</wsa:Action>
            <wsa:MessageID>urn:e2f406e3-157e-11ee-8e03-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005zmfXD6BVDg^T_I9k3yf00BSX9000IVW
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">472306146
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">22216077
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000O^0jCoyDg^T_I9w0yf1^^IiI000L1a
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
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1687934515389
                    </ns8:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    </Language>
                    <ns8:TimeStamp
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230628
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
                            <pre:OfferType>CARDS</pre:OfferType>
                            <pre:OfferDescription>PERSONAL FINANCE CARDS</pre:OfferDescription>
                            <pre:RField1>20230628</pre:RField1>
                            <pre:RField2>0</pre:RField2>
                            <pre:RField3>4</pre:RField3>
                            <pre:RField4>157500</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>1953</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>Roda Al Bustan Hotel</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC/>
                        </pre:OfferInformation>
                        <pre:OfferInformation>
                            <pre:OfferType>CARDSTL</pre:OfferType>
                            <pre:OfferDescription>CARD SALARY TRANSFER LETTER</pre:OfferDescription>
                            <pre:RField1>20230324</pre:RField1>
                            <pre:RField2>10000</pre:RField2>
                            <pre:RField3>6</pre:RField3>
                            <pre:RField4>20000</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE/>
                            <pre:EMPLOYER_DESC/>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC/>
                        </pre:OfferInformation>
                        <pre:OfferInformation>
                            <pre:OfferType>PF-STL</pre:OfferType>
                            <pre:OfferDescription>PF SALARY TRANSFER LETTER</pre:OfferDescription>
                            <pre:RField1>20230527</pre:RField1>
                            <pre:RField2>80000</pre:RField2>
                            <pre:RField3>7</pre:RField3>
                            <pre:RField4>1600000</pre:RField4>
                            <pre:RField5>Y</pre:RField5>
                            <pre:EMPLOYER_CODE>505</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>Dept. Of Health and Medical Services/Dubai</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC/>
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
                            <ns64:CustomerId>0006456</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>Elanchezhian </ns55:LastName>
                                    <ns55:FirstName>Bhuvanesh</ns55:FirstName>
                                    <ns55:MiddleName>M</ns55:MiddleName>
                                    <ns55:FullName>Bhuvanesh Elanchezhian </ns55:FullName>
                                    <ns55:FamilyName>UNLKOCSYBP</ns55:FamilyName>
                                    <ns55:TitlePrefix>Ms.</ns55:TitlePrefix>
                                    <ns55:LegalName>Bhuvanesh Elanchezhian </ns55:LegalName>
                                    <ns55:ShortName1>NRQOUVQDNIGCKXP</ns55:ShortName1>
                                    <ns55:ShortName2>TRSJMZMSSXYWTLHR</ns55:ShortName2>
                                    <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns55:PersonName>
                                    <ns55:LastName>IFOAYO</ns55:LastName>
                                    <ns55:FirstName>SJRMT</ns55:FirstName>
                                    <ns55:MiddleName>HRIMIAX</ns55:MiddleName>
                                    <ns55:FamilyName>ZNKXAEFK</ns55:FamilyName>
                                    <ns55:InLanguage>ARABIC</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber>
                                        <ns66:Phone>T0006456</ns66:Phone>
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
                                        <ns66:FaxNumber>F0006456</ns66:FaxNumber>
                                    </ns66:FaxNumbers>
                                    <ns66:EMailIAddresses>
                                        <ns66:EMailAddress/>
                                    </ns66:EMailIAddresses>
                                    <ns66:MobileNumbers>
                                        <ns66:MobileNumber>919943803916</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19670721</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:DependentInformation>
                                    <ns55:Dependents/>
                                </ns55:DependentInformation>
                                <ns55:Passport>
                                    <ns55:PassportNumber>Z1261806</ns55:PassportNumber>
                                    <ns55:IssueDate>20210530</ns55:IssueDate>
                                    <ns55:ExpireDate>20280101</ns55:ExpireDate>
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
                                <ns55:NationId>784196735158618</ns55:NationId>
                                <ns55:NationIdExpiryDate>19-SEP-2024</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>URLIEESGR</ns55:IdentSerialNum>
                                    <ns55:IDName>PASSPORT</ns55:IDName>
                                </ns55:GovtIssuedID>
                                <ns55:Languages>
                                    <ns55:PrimaryLanguage>ARB</ns55:PrimaryLanguage>
                                </ns55:Languages>
                                <ns55:Nationality>AE</ns55:Nationality>
                                <ns55:ExpatCountry>
                                    <ns55:CountryName>AE</ns55:CountryName>
                                </ns55:ExpatCountry>
                                <ns55:IsAlive>N</ns55:IsAlive>
                                <ns55:IsMinor>N</ns55:IsMinor>
                                <ns55:VisaDetails>
                                    <ns55:VisaDetail>
                                        <ns55:VisaNo>784198711303679</ns55:VisaNo>
                                        <ns55:VisaExpDate>19-SEP-2024</ns55:VisaExpDate>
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
                                <ns64:OpenDate>20080726</ns64:OpenDate>
                                <ns64:LocalBranch>034</ns64:LocalBranch>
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
                            <ns64:VIPCode>MUMAYYAZ</ns64:VIPCode>
                            <ns64:ChargeGroup>CHG_MUMAYZ</ns64:ChargeGroup>
                            <ns64:CheckDigitValueRequired>N</ns64:CheckDigitValueRequired>
                            <ns64:WhereUnknown>N</ns64:WhereUnknown>
                            <ns64:CustomerCategory>MUMAYYAZ</ns64:CustomerCategory>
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
                                            <ns62:AddressLine/>
                                        </ns62:PostalAddress>
                                        <ns66:FaxNumbers
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"/>
                                            <ns66:EMailIAddresses
                                                xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                                <ns66:EMailAddress/>
                                            </ns66:EMailIAddresses>
                                        </ns64:OfficialContactInformation>
                                        <ns64:SalaryDetails>
                                            <ns64:NetSalary>0</ns64:NetSalary>
                                            <ns64:MonthlySalary>6000</ns64:MonthlySalary>
                                            <ns64:Salary>0</ns64:Salary>
                                        </ns64:SalaryDetails>
                                    </ns64:CurrentEmployerInfo>
                                    <ns64:PreviousEmployersDetails>
                                        <ns64:PreviousEmployerDetails>
                                            <ns64:Designation>
                                                <ns64:CurrentDesignation>STAFF</ns64:CurrentDesignation>
                                            </ns64:Designation>
                                        </ns64:PreviousEmployerDetails>
                                    </ns64:PreviousEmployersDetails>
                                </ns64:CustomerProfileInformation>
                                <ns64:ChannelAccessFlags>
                                    <ns64:Channel>
                                        <ns64:ChannelName>SMS</ns64:ChannelName>
                                        <ns64:EnableFlag>Y</ns64:EnableFlag>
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
                                    <ns64:ClearanceLimitAmount>0</ns64:ClearanceLimitAmount>
                                </ns64:OverLimitDetails>
                                <ns64:CustomerLiabilities>
                                    <ns64:CustomerLiability>
                                        <ns64:LiabilityId>0006456</ns64:LiabilityId>
                                        <ns64:LiabilityAmount>-133074</ns64:LiabilityAmount>
                                        <ns64:LiabilityCurrency>AED</ns64:LiabilityCurrency>
                                        <ns64:CleanRisk>0</ns64:CleanRisk>
                                        <ns64:LiabilityBranch>034</ns64:LiabilityBranch>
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
                                            <ns64:Value>0081RBUMS</ns64:Value>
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
    response_pre_fetch_offer_details = replace_nulls(xml_to_dict(slot_my_offer_res))
    slot_max_eligible_amount = ""
    slot_max_eligible_amount_picsum = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/pf_offer_icon.png"
    slot_employer_id = ""
    slot_employer_name = ""
    slot_is_employer_name = "true"
    slot_abort = "yes"
    slot_msg = ""
    slot_NationId = ""
    slot_MonthlySalary=""
    print("slot_my_offer_res",slot_my_offer_res)
    
    # API Success case
    if get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTW00000000":
        temp = get_value_of(response_pre_fetch_offer_details, "OfferInformation") if type(get_value_of(response_pre_fetch_offer_details, "OfferInformation")) == list else [get_value_of(response_pre_fetch_offer_details, "OfferInformation")]
        slot_NationId = get_value_of(response_pre_fetch_offer_details,"NationId")
    
    
        temp = remove_blacklisted_offer(temp,"financepersonalstl")
     
        if temp:
            pf_stl_offer = temp[0]
            if not pf_stl_offer.get("OfferType") == "PF":
                
                # If pfstl offer was found
                if pf_stl_offer:
                    slot_MonthlySalary = slot_salary = pf_stl_offer.get("RField2","0")
        
                    # Salary more than 5k
                    if float(slot_MonthlySalary.replace(',',"").replace(' ',''))>=5000:
                        
                        slot_employer_id = pf_stl_offer.get("EMPLOYER_CODE") if pf_stl_offer.get("EMPLOYER_CODE") else ""
                        slot_employer_name = pf_stl_offer.get("EMPLOYER_DESC","")
                        if slot_employer_name:
                            pass 
                        else:
                            slot_employer_id = ""
                            slot_is_employer_name = "false"
    
                    #     if slot_employer_name:
                        slot_abort = "no"
                        slot_max_eligible_amount = str(pf_stl_offer.get("RField4")).replace(" ","").replace(",","")
                        slot_max_eligible_amount = float(slot_max_eligible_amount)
                        slot_max_eligible_amount = str(int(slot_max_eligible_amount - slot_max_eligible_amount%1000))
                        slot_max_eligible_amount_picsum = customize_amount(slot_max_eligible_amount)[:-3]
                        slot_terms_and_conditions = "subject to Credit Bureau check and bank’s T&C"
                        slot_user_offer_image_desc = "Personal Finance Offer"
                    #     else:
                    #         slot_abort = "no"
                    #         slot_is_employer_name = "false"
                    #         slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                    #         slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Employer Name Is Empty")
    
                    # Salary more than 5k - Fail
                    else:
                        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: Salary Less Than 5000")
                
            else:
                slot_abort = "pf"
            
        # If no pfstl offer was found
        else:
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No PFSTL Offer Available")
    
        
            
            
            
            
        
    
            
    # No offers found case
    elif get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTWSTL00023":
        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No PFSTL Offer Available")
            
    # API gave fail response - Fail 
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Pre Fetch Service API Invalid Response")
    
    print("slot_abort==>",slot_abort)
    print("slot_msg==>",slot_msg)
    
    
    
