def run():
    global slot_bypass_1443
    global slot_abort
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_allowed_offer_types
    global slot_CustomerSegment
    global slot_CustomerType
    global slot_has_cc_offer
    global slot_offers_length
    global api_status_code
    global slot_CustomerSegment
    global slot_CustomerType
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_my_offer_res
    global slot_abort
    global slot_offers_length
    global slot_user_offers_dict
    global slot_abort
    global slot_has_cc_offer
    global slot_msg
    global slot_status_code
    global slot_txn_log_to_producer
    global slot_has_cc_offer
    global channel_id
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_status_code
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_total_offers_available
    slot_bypass_1443 = False
    
    slot_abort = "yes"
    slot_user_offers_dict = {}
    slot_total_offers_available = []
    slot_allowed_offer_types =[]
    
    """slot_my_offer_res = <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/PreFetchService</wsa:Action>
            <wsa:MessageID>urn:09691901-7722-11ee-9b48-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        0062Et_MDhVDg^T_I9k3yf000iye001K12</instra:tracking.ecid>
                    <instra:tracking.FlowEventId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        535618701</instra:tracking.FlowEventId>
                    <instra:tracking.FlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        25063191</instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        0000Oi0bGHzDg^T_I9w0yf1_EtIG000Hs6</instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10977</instra:tracking.quiescing.SCAEntityId>
                </wsa:ReferenceParameters>
            </wsa:ReplyTo>
            <wsa:FaultTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
            </wsa:FaultTo>
        </env:Header>
        <env:Body xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <PreFetchDetailsResponse
                xmlns:pre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService">
                <pre:MessageResponseHeader>
                    <ns8:ServiceId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        1438</ns8:ServiceId>
                    <ns8:ServiceRequestorId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        DPA</ns8:ServiceRequestorId>
                    <ns8:ServiceProviderId
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        ESB</ns8:ServiceProviderId>
                    <ns8:RequestID
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        DPA1698669855585</ns8:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        Canonical</Language>
                    <ns8:TimeStamp
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        20231030</ns8:TimeStamp>
                    <ns8:RequestLifeCycleStage
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        RESP</ns8:RequestLifeCycleStage>
                    <ns8:MessageStatus
                        xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                        Y</ns8:MessageStatus>
                </pre:MessageResponseHeader>
                <pre:MessageResponseBody>
                    <pre:ReturnCodeDetails>
                        <pre:StatusCode>GTW00000000</pre:StatusCode>
                        <pre:StatusDesc>Success</pre:StatusDesc>
                    </pre:ReturnCodeDetails>
                    <pre:IsGCCNational>Y</pre:IsGCCNational>
                    <pre:GetOfferDetails>
                        <pre:OfferInformation>
                            <pre:OfferType>PF</pre:OfferType>
                            <pre:OfferDescription>PERSONAL FINANCE</pre:OfferDescription>
                            <pre:RField1>20231030</pre:RField1>
                            <pre:RField2>0</pre:RField2>
                            <pre:RField3>2</pre:RField3>
                            <pre:RField4 />
                            <pre:RField5>N</pre:RField5>
                            <pre:EMPLOYER_CODE>1953</pre:EMPLOYER_CODE>
                            <pre:EMPLOYER_DESC>AbuDhabi Ports</pre:EMPLOYER_DESC>
                            <pre:STMTEMPLOYER_CODE />
                            <pre:STMTEMPLOYER_DESC />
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
                            xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                            xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/CoreBankingDataServiceComposite/CoreBankingDataServiceBpel"
                            xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
                            <ns64:CustomerId>0002255</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>Kumar</ns55:LastName>
                                    <ns55:FirstName>Arun</ns55:FirstName>
                                    <ns55:MiddleName>M</ns55:MiddleName>
                                    <ns55:FullName>Arun Kumar</ns55:FullName>
                                    <ns55:FamilyName>VSXYZABCMNT</ns55:FamilyName>
                                    <ns55:LegalName>Arun Kumar</ns55:LegalName>
                                    <ns55:ShortName1>0002255</ns55:ShortName1>
                                    <ns55:ShortName2>0002255</ns55:ShortName2>
                                    <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns55:PersonName>
                                    <ns55:LastName>JOZTUJTUDILB</ns55:LastName>
                                    <ns55:FirstName>EJHCZHM</ns55:FirstName>
                                    <ns55:MiddleName>OTF</ns55:MiddleName>
                                    <ns55:FamilyName>TFLVW</ns55:FamilyName>
                                    <ns55:InLanguage>ARABIC</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber>
                                        <ns66:Phone>0527634242</ns66:Phone>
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
                                        <ns66:FaxNumber>F0002255</ns66:FaxNumber>
                                    </ns66:FaxNumbers>
                                    <ns66:EMailIAddresses>
                                        <ns66:EMailAddress>
                                            <ns66:Address>arazaq.fathullah-uat@dibuat.ae</ns66:Address>
                                        </ns66:EMailAddress>
                                    </ns66:EMailIAddresses>
                                    <ns66:MobileNumbers>
                                        <ns66:MobileNumber>0507704377</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19711226</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:DependentInformation>
                                    <ns55:Dependents />
                                </ns55:DependentInformation>
                                <ns55:Passport>
                                    <ns55:PassportNumber>G3567889</ns55:PassportNumber>
                                    <ns55:IssueDate>20210530</ns55:IssueDate>
                                    <ns55:ExpireDate>20261214</ns55:ExpireDate>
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
                                <ns55:NationIdExpiryDate>28-AUG-2028</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>784198581680123</ns55:IdentSerialNum>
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
                                        <ns55:VisaNo>784198581680182</ns55:VisaNo>
                                        <ns55:VisaExpDate>28-AUG-2028</ns55:VisaExpDate>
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
                                    <ns66:PhoneNumber />
                                    <ns66:FaxNumbers />
                                </ns66:ContactInformation>
                                <ns60:TradeLicenceDetails>
                                    <ns60:TradeLicenceNumber>VSXYZABCMNT</ns60:TradeLicenceNumber>
                                </ns60:TradeLicenceDetails>
                                <ns60:IssuerDetails />
                                <ns60:IssuerLimits>
                                    <ns60:IssuerLimit />
                                </ns60:IssuerLimits>
                            </ns60:CorporateInformation>
                            <ns62:PostalAddress
                                xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                <ns62:AddressLine>
                                    <ns62:AddressLine1>test ad 1</ns62:AddressLine1>
                                    <ns62:AddressLine2>test ad 2</ns62:AddressLine2>
                                    <ns62:AddressLine3>Dubai</ns62:AddressLine3>
                                    <ns62:AddressLine4>test ad 4</ns62:AddressLine4>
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
                                <ns64:OpenDate>20080709</ns64:OpenDate>
                                <ns64:LocalBranch>009</ns64:LocalBranch>
                                <ns64:CIFOtherInfo />
                                <ns64:UtilitiesProvided>
                                    <ns64:UtilityProvidedFlag>N</ns64:UtilityProvidedFlag>
                                </ns64:UtilitiesProvided>
                                <ns64:IsAdvised>N</ns64:IsAdvised>
                            </ns64:CIFDetails>
                            <ns64:PreferredMedia>MAIL</ns64:PreferredMedia>
                            <ns64:Joint>S</ns64:Joint>
                            <ns64:IsFrozen>N</ns64:IsFrozen>
                            <ns64:AMLDetails>
                                <ns64:AMLFlag />
                            </ns64:AMLDetails>
                            <ns64:VIPCode>RETAIL</ns64:VIPCode>
                            <ns64:ChargeGroup>CHG_MUMAYZ</ns64:ChargeGroup>
                            <ns64:CheckDigitValueRequired>N</ns64:CheckDigitValueRequired>
                            <ns64:WhereUnknown>N</ns64:WhereUnknown>
                            <ns64:CustomerCategory>RETAIL</ns64:CustomerCategory>
                            <ns64:CustomerProfileInformation>
                                <ns64:EmploymentStatus>F</ns64:EmploymentStatus>
                                <ns64:CurrentEmployerInfo>
                                    <ns64:EmployerName>1953</ns64:EmployerName>
                                    <ns64:Designation>
                                        <ns64:CurrentDesignation>OFFICER</ns64:CurrentDesignation>
                                    </ns64:Designation>
                                    <ns64:OfficialContactInformation>
                                        <ns66:PhoneNumber
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                            <ns66:Phone>12345</ns66:Phone>
                                        </ns66:PhoneNumber>
                                        <ns62:PostalAddress
                                            xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                            <ns62:AddressLine />
                                        </ns62:PostalAddress>
                                        <ns66:FaxNumbers
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" />
                                        <ns66:EMailIAddresses
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                            <ns66:EMailAddress />
                                        </ns66:EMailIAddresses>
                                    </ns64:OfficialContactInformation>
                                    <ns64:SalaryDetails>
                                        <ns64:NetSalary>0</ns64:NetSalary>
                                        <ns64:MonthlySalary>10000</ns64:MonthlySalary>
                                        <ns64:Salary>10000</ns64:Salary>
                                    </ns64:SalaryDetails>
                                </ns64:CurrentEmployerInfo>
                                <ns64:PreviousEmployersDetails>
                                    <ns64:PreviousEmployerDetails>
                                        <ns64:EmployerName>NIB</ns64:EmployerName>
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
                                    <ns64:EnableFlag>N</ns64:EnableFlag>
                                </ns64:Channel>
                                <ns64:Channel>
                                    <ns64:ChannelName>Phone</ns64:ChannelName>
                                    <ns64:EnableFlag>Y</ns64:EnableFlag>
                                </ns64:Channel>
                            </ns64:ChannelAccessFlags>
                            <ns64:TaxInfo />
                            <ns64:OverLimitDetails>
                                <ns64:OverLimitAmount>0</ns64:OverLimitAmount>
                                <ns64:ClearanceLimitAmount>0</ns64:ClearanceLimitAmount>
                            </ns64:OverLimitDetails>
                            <ns64:CustomerLiabilities>
                                <ns64:CustomerLiability>
                                    <ns64:LiabilityId>0002255</ns64:LiabilityId>
                                    <ns64:LiabilityAmount>-97823.42</ns64:LiabilityAmount>
                                    <ns64:LiabilityCurrency>AED</ns64:LiabilityCurrency>
                                    <ns64:CleanRisk>0</ns64:CleanRisk>
                                    <ns64:LiabilityBranch>009</ns64:LiabilityBranch>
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
                                        <ns64:Value>0064RBUMS</ns64:Value>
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
    
    
    
    slot_CustomerSegment = ""
    slot_CustomerType = ""
    slot_has_cc_offer = "no"
    
    response_pre_fetch_offer_details = replace_nulls(xml_to_dict(slot_my_offer_res))
    
    if api_status_code == 200:
        # print("Offers response.... ",  slot_my_offer_res)
        temp_details = response_pre_fetch_offer_details
        offer_details = temp_details['Envelope']['Body']["PreFetchDetailsResponse"]["MessageResponseBody"]
        
        slot_CustomerSegment = get_value_of(temp_details,"CustomerSegment") if get_value_of(temp_details,"CustomerSegment") else ""
        slot_CustomerType = get_value_of(temp_details,"CustomerType") if get_value_of(temp_details,"CustomerType") else ""
        
        if offer_details["ReturnCodeDetails"]["StatusCode"] == "GTW00000000":
            # print("parsing offers...")
            offers = [offer_details["GetOfferDetails"]["OfferInformation"]] if type(offer_details["GetOfferDetails"]["OfferInformation"]) is not list else offer_details["GetOfferDetails"]["OfferInformation"]
            offers = [offer for offer in offers if not offer.get("OfferType","") == "CARDSTL"]
            
            slot_abort = "no"
            
            i = 0
            offers = remove_blacklisted_offer(offers, "offer")
            print(json.dumps(offers, indent=4),"!@#$")
            for offer in offers:
                if offer["OfferType"].upper() == "CARDS":
                    # print("found card offer for user...")
                    slot_user_offers_dict[str(i)] = offer
                    slot_total_offers_available.append("PAC")
                    slot_has_cc_offer = "yes"
    
                elif offer["OfferType"].upper() == "PF":
                    slot_user_offers_dict[str(i)] = offer
                    slot_total_offers_available.append("PF")
    
                elif offer["OfferType"].upper() == "PF-STL":
                    slot_user_offers_dict[str(i)] = offers
                    slot_total_offers_available.append("PFSTL")
    
                elif offer["OfferType"].upper() == "PF-TOPUP":
                    slot_user_offers_dict[str(i)] = offers
                    slot_total_offers_available.append("PFTOPUP")
    
                elif offer["OfferType"].upper() == "PF-TOPUPSTL":
                    slot_user_offers_dict[str(i)] = offers
                    slot_total_offers_available.append("PFTOPUPSTL")
                    
                elif offer["OfferType"].upper() == "SIA":
                    slot_user_offers_dict[str(i)] = offers
                    slot_total_offers_available.append("SIA")
    
                i += 1
    
    
            slot_offers_length = len(slot_user_offers_dict)
        elif offer_details["ReturnCodeDetails"]["StatusCode"] == "GTWSTL00023":
            slot_abort = "no"
            slot_has_cc_offer = "no"
            
        else:
            # print("no offers found...")
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            
            slot_status_code = str(get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode"))
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Pre Fetch Service API Invalid Response StatusCode - {slot_status_code}")
    else:
        # print("pre approved cards api status code... ", api_status_code)
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","PreApproved Cards Offer API Failed")
        # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Fetch My Offers API Failed")
        pass
    
    slot_offers_length = len(slot_user_offers_dict)
    print("slot_total_offers_available ===> ", slot_total_offers_available)
    print("slot_user_offers_dict ===> ", slot_user_offers_dict)
    # print("slot_offers_length ===> ", slot_offers_length)
    
    
    
