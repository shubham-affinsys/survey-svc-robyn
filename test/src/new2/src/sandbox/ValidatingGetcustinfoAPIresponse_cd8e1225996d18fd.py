def run():
    global slot_email_found
    global slot_email
    global slot_CustomerType
    global slot_CustomerSegment
    global slot_FullName
    global slot_address
    global slot_temp_address_0300
    global slot_MobileNumber
    global slot_abort
    global slot_user_first_name
    global slot_user_last_name
    global slot_user_primary_lang
    global slot_country
    global slot_PassportNumber
    global slot_etb_buildingName
    global slot_etb_streetDescription
    global slot_etb_cityDescription
    global slot_uae_country
    global slot_uae_building_name
    global slot_uae_street
    global slot_etb_cityDescription
    global slot_uae_city
    global slot_etb_cityDescription
    global slot_uae_city
    global slot_uae_country
    global slot_abort
    global slot_FullName
    global slot_user_first_name
    global slot_user_last_name
    global slot_CustomerType
    global slot_CustomerSegment
    global slot_DateOfBirth
    global slot_DateOfBirth
    global slot_email
    global slot_user_primary_lang
    global slot_country
    global slot_PassportNumber
    global slot_address
    global slot_PersonInformation
    global slot_NationIdExpiryDate
    global slot_etb_Passport_ExpireDate
    global slot_etb_Passport_IssueDate
    global slot_etb_Passport_Issuer
    global slot_NationId
    global slot_CustomerSegment
    global slot_abort
    global slot_txn_log_to_producer
    global slot_email
    global slot_email_found
    global slot_email_found
    global slot_etb_buildingName
    global slot_etb_buildingName
    global slot_uae_country
    global slot_get_customer_info_response_0300
    global slot_DateOfBirth
    global slot_DateOfBirth
    global slot_email
    global slot_email
    global channel_id
    global slot_etb_streetDescription
    global slot_etb_streetDescription
    global slot_etb_cityDescription
    global slot_uae_country
    global slot_email
    global slot_get_customer_info_response_0300
    global slot_etb_buildingName
    global slot_etb_streetDescription
    global slot_etb_cityDescription
    global slot_etb_cityDescription
    global slot_etb_cityDescription
    global slot_address
    global slot_PersonInformation
    global slot_PersonInformation
    global slot_uae_country
    global slot_email
    global slot_etb_cityDescription
    global slot_address
    global slot_uae_country
    global slot_PersonInformation
    global slot_PersonInformation
    global slot_PersonInformation
    global slot_uae_city
    global slot_uae_country
    global slot_etb_buildingName
    global slot_etb_streetDescription
    global slot_uae_country
    global slot_uae_country
    """slot_get_customer_info_response_0300 = <soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.oracle.com/wsdl/CustomerService/GetCustomerInformation</wsa:Action>
            <wsa:MessageID>urn:13111592-c306-11ed-84ec-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005xiiPXh1BDg^T_I9k3yf000B62000F8Z
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">434309180
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">20382901
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OR^Fy4jDg^T_I9w0yf1^4Bl70000hR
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
                xmlns:ns53="http://xmlns.oracle.com/CustomerServiceApplication/GetCustomerInformationServiceComposite/GetCustomerInformationBpel"
                xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/"
                xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
                xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/CoreBankingDataServiceComposite/CoreBankingDataServiceBpel"
                xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
                <ns54:MessageResponseHeader>
                    <ns59:ServiceId
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0300
                    </ns59:ServiceId>
                    <ns59:ServiceRequestorId
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
                    </ns59:ServiceRequestorId>
                    <ns59:ServiceProviderId
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">CORE
                    </ns59:ServiceProviderId>
                    <ns59:RequestID
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1678866636854
                    </ns59:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    </Language>
                    <ns59:TimeStamp
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230315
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
                        <ns54:XRef>DPA1678866636854</ns54:XRef>
                        <ns54:TransactionFlag>S</ns54:TransactionFlag>
                        <ns64:CustomerInformation
                            xmlns:ns64="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
                            <ns64:CustomerId>8795819</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>name</ns55:LastName>
                                    <ns55:FirstName>test</ns55:FirstName>
                                    <ns55:MiddleName>M</ns55:MiddleName>
                                    <ns55:FullName>test M name</ns55:FullName>
                                    <ns55:FamilyName>IHYOIWU</ns55:FamilyName>
                                    <ns55:TitlePrefix>Mr</ns55:TitlePrefix>
                                    <ns55:LegalName>test M name</ns55:LegalName>
                                    <ns55:ShortName1>NVAGNAWCUTDPWVMHHKH</ns55:ShortName1>
                                    <ns55:ShortName2>UQUUIUSXPSZMMAGCCNN</ns55:ShortName2>
                                    <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns55:PersonName>
                                    <ns55:LastName>ARHXMXUQGLNJKVL</ns55:LastName>
                                    <ns55:FirstName>HNXMNWIPBZRJXFC</ns55:FirstName>
                                    <ns55:MiddleName>OGYRUXNTXLWTHBC</ns55:MiddleName>
                                    <ns55:FamilyName>PDQBOXYREOKJJIN</ns55:FamilyName>
                                    <ns55:InLanguage>ARABIC</ns55:InLanguage>
                                </ns55:PersonName>
                                <ns66:ContactInformation
                                    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                    <ns66:PhoneNumber>
                                        <ns66:Phone>T8795819</ns66:Phone>
                                    </ns66:PhoneNumber>
                                    <ns62:PostalAddress
                                        xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                        <ns62:AddressLine>
                                            <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                            <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                            <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        </ns62:AddressLine>
                                        <ns62:Country>AE</ns62:Country>
                                        <ns62:StartDate>01-1900</ns62:StartDate>
                                    </ns62:PostalAddress>
                                    <ns66:FaxNumbers>
                                        <ns66:FaxFlag>N</ns66:FaxFlag>
                                        <ns66:FaxNumber>F8795819</ns66:FaxNumber>
                                    </ns66:FaxNumbers>
                                    <ns66:EMailIAddresses>
                                        <ns66:EMailAddress/>
                                    </ns66:EMailIAddresses>
                                    <ns66:MobileNumbers>
                                        <ns66:MobileNumber>918143509635</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19800101</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:MaritalStatus>M</ns55:MaritalStatus>
                                <ns55:EducationStatus>U</ns55:EducationStatus>
                                <ns55:QualificationCode>0006</ns55:QualificationCode>
                                <ns55:DependentInformation>
                                    <ns55:Dependents/>
                                </ns55:DependentInformation>
                                <ns55:Passport>
                                    <ns55:PassportNumber>8611246</ns55:PassportNumber>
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
                                <ns55:NationId>784198718795819</ns55:NationId>
                                <ns55:NationIdExpiryDate>02-FEB-2021</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>784198718795819</ns55:IdentSerialNum>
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
                                        <ns55:VisaNo>VSXYZABCMNT</ns55:VisaNo>
                                        <ns55:VisaExpDate>02-FEB-2025</ns55:VisaExpDate>
                                    </ns55:VisaDetail>
                                </ns55:VisaDetails>
                            </ns55:PersonInformation>
                            <ns62:PostalAddress
                                xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                <ns62:AddressLine>
                                    <ns62:AddressLine1>test ad 1</ns62:AddressLine1>
                                    <ns62:AddressLine2>test ad 2</ns62:AddressLine2>
                                    <ns62:AddressLine3>test ad 3</ns62:AddressLine3>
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
                                <ns64:OpenDate>20040324</ns64:OpenDate>
                                <ns64:LocalBranch>005</ns64:LocalBranch>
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
                                <ns64:AMLFlag>N</ns64:AMLFlag>
                                <ns64:AMLRequired>N</ns64:AMLRequired>
                            </ns64:AMLDetails>
                            <ns64:VIPCode>MUMAYYAZ</ns64:VIPCode>
                            <ns64:MailResponseRequired>N</ns64:MailResponseRequired>
                            <ns64:ChargeGroup>CHG_MUMAYZ</ns64:ChargeGroup>
                            <ns64:CheckDigitValueRequired>N</ns64:CheckDigitValueRequired>
                            <ns64:WhereUnknown>N</ns64:WhereUnknown>
                            <ns64:CustomerCategory>MUMAYYAZ</ns64:CustomerCategory>
                            <ns64:Introducer>0</ns64:Introducer>
                            <ns64:CustomerProfileInformation>
                                <ns64:EmploymentStatus>F</ns64:EmploymentStatus>
                                <ns64:CurrentEmployerInfo>
                                    <ns64:EmployerName>247</ns64:EmployerName>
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
                                            <ns62:AddressLine>
                                                <ns62:AddressLine1>3811</ns62:AddressLine1>
                                                <ns62:AddressLine2>RAS ALKHAIMAH</ns62:AddressLine2>
                                                <ns62:AddressLine3>.</ns62:AddressLine3>
                                            </ns62:AddressLine>
                                            <ns62:Country>AE</ns62:Country>
                                        </ns62:PostalAddress>
                                        <ns66:FaxNumbers
                                            xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"/>
                                            <ns66:EMailIAddresses
                                                xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                                <ns66:EMailAddress>
                                                    <ns66:Address>XXXXX</ns66:Address>
                                                </ns66:EMailAddress>
                                            </ns66:EMailIAddresses>
                                        </ns64:OfficialContactInformation>
                                        <ns64:SalaryDetails>
                                            <ns64:SalaryDay>30</ns64:SalaryDay>
                                            <ns64:OtherExpenses>0</ns64:OtherExpenses>
                                            <ns64:AmountCurrency>AED</ns64:AmountCurrency>
                                            <ns64:MonthlySalary>0</ns64:MonthlySalary>
                                            <ns64:Salary>0</ns64:Salary>
                                        </ns64:SalaryDetails>
                                        <ns64:EmployeeId>0</ns64:EmployeeId>
                                    </ns64:CurrentEmployerInfo>
                                    <ns64:PreviousEmployersDetails>
                                        <ns64:PreviousEmployerDetails>
                                            <ns64:EmployerName>NIB</ns64:EmployerName>
                                            <ns64:Designation/>
                                        </ns64:PreviousEmployerDetails>
                                    </ns64:PreviousEmployersDetails>
                                </ns64:CustomerProfileInformation>
                                <ns64:ReferByReletionship>WALKIN</ns64:ReferByReletionship>
                                <ns64:ChannelAccessFlags>
                                    <ns64:Channel>
                                        <ns64:ChannelName>SMS</ns64:ChannelName>
                                        <ns64:EnableFlag>Y</ns64:EnableFlag>
                                    </ns64:Channel>
                                    <ns64:Channel>
                                        <ns64:ChannelName>Internet</ns64:ChannelName>
                                        <ns64:EnableFlag>N</ns64:EnableFlag>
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
                                <ns64:TaxInfo>
                                    <ns64:ConTaxCertificateRequired>N</ns64:ConTaxCertificateRequired>
                                    <ns64:IndivisualTaxCertificateRequired>N</ns64:IndivisualTaxCertificateRequired>
                                </ns64:TaxInfo>
                                <ns64:OverLimitDetails>
                                    <ns64:OverLimitAmount>0</ns64:OverLimitAmount>
                                    <ns64:Currency>AED</ns64:Currency>
                                    <ns64:ClearanceLimitAmount>0</ns64:ClearanceLimitAmount>
                                </ns64:OverLimitDetails>
                                <ns64:CustomerLiabilities>
                                    <ns64:CustomerLiability>
                                        <ns64:LiabilityId>8795819</ns64:LiabilityId>
                                        <ns64:LiabilityAmount>-38435</ns64:LiabilityAmount>
                                        <ns64:LiabilityCurrency>AED</ns64:LiabilityCurrency>
                                        <ns64:CleanRisk>0</ns64:CleanRisk>
                                        <ns64:LiabilityBranch>005</ns64:LiabilityBranch>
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
                                            <ns64:Value>0057RBUMS</ns64:Value>
                                        </ns64:Data>
                                    </ns64:CompData>
                                </ns64:CustomerMiscellaneous>
                            </ns64:CustomerInformation>
                        </ns54:CustomersDetails>
                    </ns54:MessageResponseBody>
                </GetCustomerInformationResponse>
            </env:Body>
        </soapenv:Envelope>"""
    
    
    response_dict = replace_nulls(xml_to_dict(slot_get_customer_info_response_0300))
    slot_email_found = "no"
    slot_email = ""
    slot_CustomerType =""
    slot_CustomerSegment = ""
    slot_FullName = ""
    slot_address = ""
    slot_temp_address_0300 = ""
    slot_MobileNumber = ""
    slot_abort = "yes"
    slot_user_first_name = ""
    slot_user_last_name = ""
    slot_user_primary_lang = ""
    slot_country = ""
    slot_PassportNumber =""
    slot_etb_buildingName = ""
    slot_etb_streetDescription = ""
    slot_etb_cityDescription = ""
    slot_uae_country = "02"
    
    if get_value_of(response_dict,"MessageResponseBody").get("CustomersDetails").get("CustomerInformation").get("PersonInformation"):
        slot_abort = "no"
        temp = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_FullName = temp[0].get("FullName","")
        temp_fname = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_user_first_name = temp_fname[0].get("FirstName","")
        temp_lname = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_user_last_name = temp_lname[0].get("LastName","")
        temp2= get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_CustomerType = get_value_of(response_dict, "CustomerType")
        slot_CustomerSegment = get_value_of(response_dict, "CustomerSegment")
        slot_DateOfBirth = get_value_of(response_dict,"DateOfBirth")
        slot_DateOfBirth = slot_DateOfBirth if slot_DateOfBirth else ""
        slot_email = get_element_from_dict(response_dict, "ContactInformation").get("EMailIAddresses").get("EMailAddress")
        if type(slot_email) == str:
            slot_email = ""
        else:
            slot_email = slot_email.get("Address","")
            
        temp3= get_value_of(response_dict, "CustomerInformation") if type(get_value_of(response_dict, "CustomerInformation")) == list else [get_value_of(response_dict, "CustomerInformation")]
        slot_user_primary_lang = get_element_from_dict(remove_namespace(slot_get_customer_info_response_0300), "PrimaryLanguage")
        slot_country = get_value_of(response_dict, "Nationality")
        slot_PassportNumber = get_value_of(response_dict, "Passport").get("PassportNumber","")
        temp_addresses = temp3[0]["PostalAddress"]["AddressLine"]
        # print(f"temp_addresses --> {temp_addresses}")
        if temp_addresses:
            if "AddressLine1" in temp_addresses:
                slot_etb_buildingName = temp_addresses["AddressLine1"]
    
            if "AddressLine2" in temp_addresses:
                slot_etb_streetDescription = temp_addresses["AddressLine2"]
    
            if "AddressLine3" in temp_addresses:
                slot_etb_cityDescription = temp_addresses["AddressLine3"]
    
            if "AddressLine4" in temp_addresses:
    
                if slot_etb_cityDescription:
                    slot_etb_cityDescription += " "
    
                slot_etb_cityDescription += temp_addresses["AddressLine4"]
    
            for k,v in temp_addresses.items():
                if v:
                    slot_address += " " + v
            # t1 = x.get("PostalAddress").get("AddressLine").get("AddressLine1")
            # t2 = x.get("PostalAddress").get("AddressLine").get("AddressLine2")
            # t3 = x.get("PostalAddress").get("AddressLine").get("AddressLine3")
            # t4 = x.get("PostalAddress").get("AddressLine").get("AddressLine4")
    
        slot_address = slot_address.strip()
        
        ## Fetching document datails
        slot_PersonInformation = get_value_of(response_dict,"PersonInformation")
        slot_NationIdExpiryDate = slot_PersonInformation.get("NationIdExpiryDate","")
        slot_etb_Passport_ExpireDate = slot_PersonInformation.get("Passport",{}).get("ExpireDate","")
        slot_etb_Passport_IssueDate = slot_PersonInformation.get("Passport",{}).get("IssueDate","")
        slot_etb_Passport_Issuer = slot_PersonInformation.get("Passport",{}).get("Country","")
        slot_NationId = slot_PersonInformation.get("NationId", None)
    
    
    
    if slot_CustomerSegment in ["STAFF", "STAFFEX"]:
        slot_abort = "staff"
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed", "DIB Staff")
        
    if slot_email == "":
        slot_email_found = "no"
    else:
        slot_email_found = "yes"
        
        
    slot_uae_building_name = slot_etb_buildingName if slot_etb_buildingName else (slot_etb_streetDescription if slot_etb_streetDescription else slot_etb_cityDescription)
    slot_uae_street = slot_etb_cityDescription
    slot_uae_city = slot_etb_cityDescription
    
    temp_city = (slot_etb_buildingName + slot_etb_streetDescription + slot_uae_city).lower().replace(" ", "")
    
    if "abudhabi" in temp_city:
        slot_uae_country = "01"
    elif "dubai" in temp_city:
        slot_uae_country = "02"
    elif "sharj" in temp_city:
        slot_uae_country = "03"
    elif "ajman" in temp_city:
        slot_uae_country = "04"
    elif "quwain" in temp_city:
        slot_uae_country = "05"
    elif "rasal" in temp_city:
        slot_uae_country = "06"
    elif "fuja" in temp_city:
        slot_uae_country = "07"
    
    slot_uae_city = slot_uae_country
