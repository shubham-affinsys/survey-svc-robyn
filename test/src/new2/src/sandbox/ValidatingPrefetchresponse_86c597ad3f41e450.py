def run():
    global slot_max_eligible_amount
    global slot_employer_id
    global slot_employer_name
    global slot_abort
    global slot_row
    global slot_msg
    global slot_terms_and_conditions
    global slot_user_offer_image_desc
    global slot_NationId
    global slot_logo
    global slot_NationId
    global slot_my_offer_res
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_employer_name
    global slot_abort
    global slot_max_eligible_amount
    global slot_employer_id
    global slot_terms_and_conditions
    global slot_user_offer_image_desc
    global slot_employer_name
    global slot_abort
    global channel_id
    global channel_id
    global channel_id
    global slot_employer_id
    global slot_is_employer_name
    """slot_my_offer_res =<soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/PreFetchService</wsa:Action>
            <wsa:MessageID>urn:0b9c2f42-13fe-11ee-8e03-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005zkH_SuDzDg^T_I9h8if005bhZ0000Gk
                    
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">471733053
                    
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">22194307
                    
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OZqsfKADg^T_I9w0yf1^^IiI000I9b
                    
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
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1687769230355
                    
                    </ns8:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    
                    </Language>
                    <ns8:TimeStamp
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230626
                    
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
                    <pre:IsGCCNational>N</pre:IsGCCNational>
                    <pre:GetOfferDetails>
                        <pre:OfferInformation>
                            <pre:OfferType>CARDSTL</pre:OfferType>
                            <pre:OfferDescription>CARD SALARY TRANSFER LETTER</pre:OfferDescription>
                            <pre:RField1>20230326</pre:RField1>
                            <pre:RField2>25000</pre:RField2>
                            <pre:RField3>6</pre:RField3>
                            <pre:RField4>50000</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>1481</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>ROYAL CATERING SERVICES LLC</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC>AGILITY ABU DHABI PJSC PO BOX 93971</pre:STMTEMPLOYER_DESC>
                        </pre:OfferInformation>
                        <pre:OfferInformation>
                            <pre:OfferType>PF-TOPUP</pre:OfferType>
                            <pre:OfferDescription>PERSONAL FINANCE TOPUP</pre:OfferDescription>
                            <pre:RField1>20230626</pre:RField1>
                            <pre:RField2>0</pre:RField2>
                            <pre:RField3>3</pre:RField3>
                            <pre:RField4>65000</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>20237</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>Al Ittihad Private School - Al Mamzar</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC>ALITTIHAD PVT.  SCHOOL</pre:STMTEMPLOYER_DESC>
                        </pre:OfferInformation>
                        <pre:OfferInformation>
                            <pre:OfferType>PF-TOPUPSTL</pre:OfferType>
                            <pre:OfferDescription>PERSONAL FINANCE LC STL</pre:OfferDescription>
                            <pre:RField1>20230626</pre:RField1>
                            <pre:RField2/>
                            <pre:RField3>5</pre:RField3>
                            <pre:RField4>1800000</pre:RField4>
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>20237</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>Al Ittihad Private School - Al Mamzar</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE/>
                            <pre:STMTEMPLOYER_DESC>ALITTIHAD PVT.  SCHOOL</pre:STMTEMPLOYER_DESC>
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
                            <ns64:CustomerId>0005834</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>Singh</ns55:LastName>
                                    <ns55:FirstName>Komal</ns55:FirstName>
                                    <ns55:MiddleName>M</ns55:MiddleName>
                                    <ns55:FullName>Komal Singh</ns55:FullName>
                                    <ns55:FamilyName>ICUMWDLZYUSE</ns55:FamilyName>
                                    <ns55:LegalName>Komal Singh</ns55:LegalName>
                                    <ns55:ShortName1>STSOV</ns55:ShortName1>
                                    <ns55:ShortName2>STSOV</ns55:ShortName2>
                                    <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns55:PersonName>
                                    <ns55:LastName>UJZ</ns55:LastName>
                                    <ns55:FirstName>YXAM</ns55:FirstName>
                                    <ns55:MiddleName>HYZSIILLV</ns55:MiddleName>
                                    <ns55:FamilyName>OBHI</ns55:FamilyName>
                                    <ns55:InLanguage>ARABIC</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber>
                                        <ns66:Phone>T0005834</ns66:Phone>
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
                                        <ns66:FaxNumber>F0005834</ns66:FaxNumber>
                                    </ns66:FaxNumbers>
                                    <ns66:EMailIAddresses>
                                        <ns66:EMailAddress/>
                                    </ns66:EMailIAddresses>
                                    <ns66:MobileNumbers>
                                        <ns66:MobileNumber>919304047517</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19800101</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:DependentInformation>
                                    <ns55:Dependents/>
                                </ns55:DependentInformation>
                                <ns55:Passport>
                                    <ns55:PassportNumber>Z12345678</ns55:PassportNumber>
                                    <ns55:IssueDate>20210530</ns55:IssueDate>
                                    <ns55:ExpireDate>20260618</ns55:ExpireDate>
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
                                <ns55:NationId>784197459283061</ns55:NationId>
                                <ns55:NationIdExpiryDate>10-APR-2024</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>784197459283061</ns55:IdentSerialNum>
                                    <ns55:IDName>NATIONAL-ID</ns55:IDName>
                                </ns55:GovtIssuedID>
                                <ns55:Languages>
                                    <ns55:PrimaryLanguage>ARB</ns55:PrimaryLanguage>
                                </ns55:Languages>
                                <ns55:Nationality>EG</ns55:Nationality>
                                <ns55:ExpatCountry>
                                    <ns55:CountryName>AE</ns55:CountryName>
                                </ns55:ExpatCountry>
                                <ns55:IsAlive>N</ns55:IsAlive>
                                <ns55:IsMinor>N</ns55:IsMinor>
                                <ns55:VisaDetails>
                                    <ns55:VisaDetail>
                                        <ns55:VisaNo>784197459283061</ns55:VisaNo>
                                        <ns55:VisaExpDate>30-MAY-2024</ns55:VisaExpDate>
                                        <ns55:VisaIssueDate>11-APR-2019</ns55:VisaIssueDate>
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
                                <ns64:OpenDate>20080723</ns64:OpenDate>
                                <ns64:LocalBranch>040</ns64:LocalBranch>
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
                            <ns64:VIPCode>JOHARA</ns64:VIPCode>
                            <ns64:ChargeGroup>CHG_JOHARA</ns64:ChargeGroup>
                            <ns64:CheckDigitValueRequired>N</ns64:CheckDigitValueRequired>
                            <ns64:WhereUnknown>N</ns64:WhereUnknown>
                            <ns64:CustomerCategory>JOHARA</ns64:CustomerCategory>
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
                                            <ns64:MonthlySalary>0</ns64:MonthlySalary>
                                            <ns64:Salary>0</ns64:Salary>
                                        </ns64:SalaryDetails>
                                    </ns64:CurrentEmployerInfo>
                                    <ns64:PreviousEmployersDetails>
                                        <ns64:PreviousEmployerDetails>
                                            <ns64:Designation>
                                                <ns64:CurrentDesignation>.</ns64:CurrentDesignation>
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
                                        <ns64:LiabilityId>0005834</ns64:LiabilityId>
                                        <ns64:LiabilityAmount>-4334</ns64:LiabilityAmount>
                                        <ns64:LiabilityCurrency>AED</ns64:LiabilityCurrency>
                                        <ns64:CleanRisk>0</ns64:CleanRisk>
                                        <ns64:LiabilityBranch>040</ns64:LiabilityBranch>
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
        </soapenv:Envelope>"""
        
    import json
    import base64
    response_pre_fetch_offer_details=replace_nulls(xml_to_dict(slot_my_offer_res))
    slot_max_eligible_amount = ""
    slot_employer_id = ""
    slot_employer_name = ""
    slot_abort = "yes"
    slot_row = []
    slot_msg = ""
    slot_terms_and_conditions = ""
    slot_user_offer_image_desc = ""
    slot_NationId = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/pf_offer_icon.png"
    
    if get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTW00000000":
        temp = get_value_of(response_pre_fetch_offer_details, "OfferInformation") if type(get_value_of(response_pre_fetch_offer_details, "OfferInformation")) == list else [get_value_of(response_pre_fetch_offer_details, "OfferInformation")]
        slot_NationId = get_value_of(response_pre_fetch_offer_details,"NationId")
        
        temp = remove_blacklisted_offer(temp,"financepersonaltopup")
        if temp:
            pf_topup = temp[0]
            if pf_topup.get("OfferType") == "PF-TOPUP":
                slot_employer_name = pf_topup.get("EMPLOYER_DESC")
                # if slot_employer_name:
                slot_abort = "no"
                slot_max_eligible_amount = customize_amount(str(pf_topup.get("RField4"))) if pf_topup.get("RField4") else "0"
                slot_employer_id = pf_topup.get("EMPLOYER_CODE") if pf_topup.get("EMPLOYER_CODE") else ""
                slot_terms_and_conditions = "subject to Credit Bureau check and bank’s T&C"
                slot_user_offer_image_desc = "PRE APPROVED PERSONAL FINANCE TOPUP"
                
                if slot_employer_name:
                    pass 
                else:
                    slot_employer_id = ""
                    slot_is_employer_name = "false"
                    
                # Employer desc is empty
                # else:
                #     slot_abort = "yes"
                #     slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                #     slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Employer Name Is Empty")
            
            else:
                slot_abort = "financepersonaltopupstl"
                
        else:
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No PF-TOPUP Offer Available")
                
    elif get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTWSTL00023":
        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No PF Offer Available")
    
    else:
        #slot_msg = get_value_of(response_pre_fetch_offer_details,"StatusDesc")
        # print("pre approved cards api status code... ", api_status_code)
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Pre Fetch Service API Invalid Response")
        
    # if not slot_max_eligible_amount:
    #     slot_msg = "Unfortunately there are no offers available to you. Please try again later."
    #     slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No PF Offer Available")
    
    
