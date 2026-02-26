def run():
    global slot_email_found
    global slot_email
    global slot_get_customer_info_response_0300
    global slot_email
    global slot_email
    global slot_email
    global slot_email_found
    global slot_email_found
    global slot_email
    global slot_email
    global slot_email
    global slot_email
    """res=<soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.oracle.com/wsdl/CustomerService/GetCustomerInformation</wsa:Action>
            <wsa:MessageID>urn:c653c2c8-8b95-11ee-b3f4-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0062jbs8qKMDg^T_I9h8if0069FI000106
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">559233741
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">25979211
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000Ok6dVH_Dg^T_I9w0yf1_NpUF0009^g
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
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1700918586243
                    </ns59:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    </Language>
                    <ns59:TimeStamp
                        xmlns:ns59="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20231125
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
                        <ns54:XRef>DPA1700918586243</ns54:XRef>
                        <ns54:TransactionFlag>S</ns54:TransactionFlag>
                        <ns64:CustomerInformation
                            xmlns:ns64="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
                            <ns64:CustomerId>0002255</ns64:CustomerId>
                            <ns55:PersonInformation
                                xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                                <ns55:PersonName>
                                    <ns55:LastName>reddy</ns55:LastName>
                                    <ns55:FirstName>chandra</ns55:FirstName>
                                    <ns55:MiddleName>mouli</ns55:MiddleName>
                                    <ns55:FullName>chandra mouli</ns55:FullName>
                                    <ns55:FamilyName>VSXYZABCMNT</ns55:FamilyName>
                                    <ns55:LegalName>chandra mouli</ns55:LegalName>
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
                                        <ns66:MobileNumber>919304047517</ns66:MobileNumber>
                                    </ns66:MobileNumbers>
                                </ns66:ContactInformation>
                                <ns55:DateOfBirth>19711226</ns55:DateOfBirth>
                                <ns55:Gender>M</ns55:Gender>
                                <ns55:DependentInformation>
                                    <ns55:Dependents/>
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
                                <ns55:NationId>784198249653600</ns55:NationId>
                                <ns55:NationIdExpiryDate>28-AUG-2028</ns55:NationIdExpiryDate>
                                <ns55:GovtIssuedID>
                                    <ns55:IdentSerialNum>784198249653688</ns55:IdentSerialNum>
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
                                <ns57:CustStatusCode>N</ns57:CustStatusCode>
                                <ns57:StatusDescription>O</ns57:StatusDescription>
                            </ns57:CustomerStatus>
                            <ns64:CIFDetails>
                                <ns64:OpenDate>20080709</ns64:OpenDate>
                                <ns64:LocalBranch>009</ns64:LocalBranch>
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
                                <ns64:TaxInfo/>
                                <ns64:OverLimitDetails>
                                    <ns64:OverLimitAmount>0</ns64:OverLimitAmount>
                                    <ns64:ClearanceLimitAmount>0</ns64:ClearanceLimitAmount>
                                </ns64:OverLimitDetails>
                                <ns64:CustomerLiabilities>
                                    <ns64:CustomerLiability>
                                        <ns64:LiabilityId>0002255</ns64:LiabilityId>
                                        <ns64:LiabilityAmount>-27822.42</ns64:LiabilityAmount>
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
                        </ns54:CustomersDetails>
                    </ns54:MessageResponseBody>
                </GetCustomerInformationResponse>
            </env:Body>
        </soapenv:Envelope>
    """
    
    
    
    
    
    
    
    # email_not_found = True
    # import re
    # email = re.findall(r'<ns66:EMailAddress><ns66:Address>(.*?)</ns66:Address></ns66:EMailAddress>',slot_get_customer_info_response_0300)
    # for i in email:
    #     if re.match("^[a-zA-Z0-9-_]+@[a-zA-Z0-9]+\.[a-z]",i):
    #         slot_email = i
    #         email_not_found = False
    #         break
    
    # if email_not_found:
    #     # slot_email = ""
    #     slot_email = email[0] if len(email)>0 else ""
    
    
    def mask_email(slot_email):
        mask = "xxxxx"
        at = slot_email.index('@')
        if(at>2):
            masklen = int(min(max(at//2,2),4))
            start = int((at-masklen)/2)
            if start==0:
                start=1
            return slot_email[0:start]+mask[0:masklen]+slot_email[start+masklen:]
        return slot_email
        
    response_dict = xml_to_dict(slot_get_customer_info_response_0300)
    slot_email_found = "no"
    try:
        person_info = get_value_of(response_dict,"CustomersDetails")
        person_info_list = person_info[0] if type(person_info)==list else person_info
        slot_email = person_info_list.get("CustomerInformation").get("PersonInformation").get("ContactInformation").get("EMailIAddresses").get("EMailAddress").get("Address")
        # if slot_email and re.match("^[a-zA-Z0-9-_.]+@[a-zA-Z0-9]+\.[a-z]",slot_email):
        if slot_email:
            slot_email = mask_email(slot_email)
            slot_email_found = "yes"
    except:
        slot_email_found = "no"
        
       
