def run():
    global slot_max_eligible_amount
    global slot_max_eligible_amount_temp
    global slot_employer_id
    global slot_employer_name
    global slot_is_employer_name
    global slot_abort
    global slot_row
    global slot_msg
    global slot_sia_offer_details
    global slot_sia_offer
    global slot_NationId
    global slot_bypass_offer
    global slot_my_offer_res
    global slot_my_offer_res
    global slot_sia_offer_details
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_sia_offer
    global slot_status_code
    global slot_txn_log_to_producer
    global slot_employer_name
    global slot_abort
    global slot_max_eligible_amount
    global slot_max_eligible_amount_temp
    global slot_payment_amount_choice
    global slot_max_eligible_amount
    global slot_employer_id
    global slot_acc_num
    global slot_1438_salary
    global slot_NationId
    global slot_employer_name
    global slot_txn_log_to_producer
    global slot_sia_offer_details
    global slot_sia_offer
    global slot_sia_offer_details
    global slot_max_eligible_amount
    global slot_employer_id
    global slot_is_employer_name
    global slot_sia_offer_details
    global slot_sia_offer_details
    global slot_sia_offer_details
    global slot_sia_offer_details
    global slot_sia_offer_details
    global slot_sia_offer_details
    global slot_sia_initiation_channel
    global slot_sia_initiation_channel
    global slot_status_code
    global slot_sia_initiation_channel
    global slot_sia_offer_details
    global slot_sia_initiation_channel
    if slot_bypass_offer != "no":
        slot_my_offer_res="""<PreFetchDetailsResponse xmlns:ns4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:fn="http://www.w3.org/2005/xpath-functions" xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java" xmlns:ns28="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation" xmlns:pre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService">
            <MessageResponseHeader>
                <ns8:ServiceId  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1438</ns8:ServiceId>
                <ns8:ServiceRequestorId     xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns8:ServiceRequestorId>
                <ns8:ServiceProviderId  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns8:ServiceProviderId>
                <ns8:RequestID  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000105184745</ns8:RequestID>
                <Language   xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
                <ns8:TimeStamp  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">05-03-2025 12:20:42</ns8:TimeStamp>
                <ns8:RequestLifeCycleStage  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns8:RequestLifeCycleStage>
                <ns8:MessageStatus  xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns8:MessageStatus>
            </MessageResponseHeader>
            <MessageResponseBody>
                <ReturnCodeDetails>
                    <StatusCode>GTW00000000</StatusCode>
                    <StatusDesc>Success</StatusDesc>
                </ReturnCodeDetails>
                <IsGCCNational>N</IsGCCNational>
                <DocumentExpiry>
                    <DocumentInformation>
                        <DocumentType>PASSPORT</DocumentType>
                        <DocumentID></DocumentID>
                        <IssueDate>20140819</IssueDate>
                        <ExpiryDate>20240818</ExpiryDate>
                        <NotificationFlag>STOP</NotificationFlag>
                        <GracePeriodEndDate>20240818</GracePeriodEndDate>
                        <RetryCount>1</RetryCount>
                        <RField1>20250203</RField1>
                    </DocumentInformation>
                    <DocumentInformation>
                        <DocumentType>KYC</DocumentType>
                        <ExpiryDate>24-DEC-2022</ExpiryDate>
                        <RetryCount>1</RetryCount>
                        <NotificationFlag>STOP</NotificationFlag>
                        <GracePeriodEndDate>20221224</GracePeriodEndDate>
                        <RField1>20250203</RField1>
                    </DocumentInformation>
                    <DocumentInformation>
                        <DocumentType>EID</DocumentType>
                        <DocumentID></DocumentID>
                        <ExpiryDate>19500102</ExpiryDate>
                        <NotificationFlag>STOP</NotificationFlag>
                        <GracePeriodEndDate></GracePeriodEndDate>
                        <RetryCount>1</RetryCount>
                    </DocumentInformation>
                    <CanSkip>N</CanSkip>
                    <CanSkipKyc>N</CanSkipKyc>
                    <RField6> RESIDENCY : AE NATIONALITY : IN VISA EXPIRY : </RField6>
                    <RField7>Y</RField7>
                </DocumentExpiry>
                <GetOfferDetails>
                    <OfferInformation>
                        <OfferType>SIA</OfferType>
                        <OfferDescription>SALARY IN ADVANCE</OfferDescription>
                        <RField1>20250305</RField1>
                        <RField2>13000</RField2>
                        <RField3>N</RField3>
                        <RField4>001580192551701</RField4>
                        <RField5>WhatsApp</RField5>
                        <EMPLOYER_CODE/>
                        <EMPLOYER_DESC/>
                        <STMTEMPLOYER_CODE>Dubai</STMTEMPLOYER_CODE>
                        <STMTEMPLOYER_DESC>Dubai Customer</STMTEMPLOYER_DESC>
                    </OfferInformation>
                    <OfferInformation>
                        <OfferType>PF</OfferType>
                        <OfferDescription>PERSONAL FINANCE</OfferDescription>
                        <RField1>20231030</RField1>
                        <RField2>0</RField2>
                        <RField3>2</RField3>
                        <RField4/>
                        <RField5>N</RField5>
                        <EMPLOYER_CODE>1953</EMPLOYER_CODE>
                        <EMPLOYER_DESC>AbuDhabi Ports</EMPLOYER_DESC>
                        <STMTEMPLOYER_CODE />
                        <STMTEMPLOYER_DESC />
                    </OfferInformation>
                    <ExclusionFlag>N</ExclusionFlag>
                    <RemindLaterFlag>N</RemindLaterFlag>
                </GetOfferDetails>
                <KYCInformation>
                    <IndivisualKYCInformations>
                        <IndividualKYCInformation>
                            <ns7:RiskDetails    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">
                                <ns7:CurrentRisk>
                                    <ns7:RiskClass>AN</ns7:RiskClass>
                                    <ns7:RiskReason/>
                                    <ns7:RiskDate>24-DEC-2022</ns7:RiskDate>
                                    <ns7:Remarks/>
                                </ns7:CurrentRisk>
                            </ns7:RiskDetails>
                            <ns7:RiskReAssessmentDate   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:OtherSourceOfIncome    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:OriginCountry  xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">IN</ns7:OriginCountry>
                            <ns7:SourceFund     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:PEP    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns7:PEP>
                            <ns7:PEPDetail  xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:CDDCheck   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:WebAddress     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:DateTime   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:Nationality    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">IN</ns7:Nationality>
                            <ns7:CountryOfResidence     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">AE</ns7:CountryOfResidence>
                            <ns7:LineOfBusiness     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:Occupation     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:PurposeOfAccount   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:PurposeOfAccountDetails    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">11</ns7:PurposeOfAccountDetails>
                            <ns7:UAECentralBankBlacklist    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N N</ns7:UAECentralBankBlacklist>
                            <ns7:DIBInternalBlacklist   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N </ns7:DIBInternalBlacklist>
                            <ns7:WorldBankBlacklist     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:GovernmentEmployee     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N </ns7:GovernmentEmployee>
                            <ns7:NoOfCashTransactions   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:ValueOfCashTransactions    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:NoOfNonCashTransactions    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:ValueOfNonCashTransactions     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:OtherSources   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:OverallRiskClassification  xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:RiskClassificationDate     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:GCApprovalOtherReasons     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:GCApprovalOtherRemarks     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:GCApprovalRequired     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:POAProvided    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:POAApproved    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns7:POAApproved>
                            <ns7:POAHolderResidence     xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:POAHolderNationality   xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                            <ns7:UAERulingFamily    xmlns:ns7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns7:UAERulingFamily>
                        </IndividualKYCInformation>
                    </IndivisualKYCInformations>
                </KYCInformation>
                <FATCAInformation>
                    <IndivisualFATCAInformations>
                        <IndividualFATCAInformation>
                            <ns29:OriginCountry     xmlns:ns29="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation">IN</ns29:OriginCountry>
                        </IndividualFATCAInformation>
                    </IndivisualFATCAInformations>
                </FATCAInformation>
                <ns14:CustomerRecord    xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
                    <ns64:CustomerInformation   xmlns:ns64="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation" xmlns:ns154="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Customer/GetCustomerInfoServiceAPI" xmlns:ns53="http://xmlns.oracle.com/CustomerServiceApplication/GetCustomerInformationServiceComposite/GetCustomerInformationBpel" xmlns:ns153="http://xmlns.oracle.com/CustomerServiceApplication/GetCustomerInfoComposite/GetCustomerInfoServiceAPIBpel" xmlns:ns152="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation" xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/CoreBankingDataServiceComposite/CoreBankingDataServiceBpel" xmlns:ns199="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Account/GetAccountDetailsServiceAPI" xmlns:inp2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails" xmlns:ns156="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/GetCustomerCommunicationInfoDbOutput" xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
                        <ns64:CustomerId>1234567</ns64:CustomerId>
                        <ns55:PersonInformation     xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                            <ns55:PersonName>
                                <ns55:LastName>Jafta</ns55:LastName>
                                <ns55:FirstName>Archana</ns55:FirstName>
                                <ns55:FullName>Archana Jafta</ns55:FullName>
                                <ns55:FamilyName>Jafta</ns55:FamilyName>
                                <ns55:TitlePrefix>Mr.</ns55:TitlePrefix>
                                <ns55:LegalName>Archana Jafta</ns55:LegalName>
                                <ns55:ShortName1>Archana Jafta</ns55:ShortName1>
                                <ns55:InLanguage>ENGLISH</ns55:InLanguage>
                            </ns55:PersonName>
                            <ns55:PersonName>
                                <ns55:InLanguage>ARABIC</ns55:InLanguage>
                            </ns55:PersonName>
                            <ns55:CountryOfResidence>AE</ns55:CountryOfResidence>
                            <ns66:ContactInformation    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                <ns66:PhoneNumber/>
                                <ns62:PostalAddress     xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>Al Ghubaiba</ns62:AddressLine1>
                                        <ns62:AddressLine2>.</ns62:AddressLine2>
                                        <ns62:AddressLine3>Al Ghubaiba</ns62:AddressLine3>
                                    </ns62:AddressLine>
                                    <ns62:Country>AE</ns62:Country>
                                </ns62:PostalAddress>
                                <ns66:FaxNumbers/>
                                <ns66:EMailIAddresses>
                                    <ns66:EMailAddress>
                                        <ns66:IsPrimary>N</ns66:IsPrimary>
                                    </ns66:EMailAddress>
                                </ns66:EMailIAddresses>
                                <ns66:MobileNumbers>
                                    <ns66:MobileNumber>+650623456789</ns66:MobileNumber>
                                </ns66:MobileNumbers>
                            </ns66:ContactInformation>
                            <ns55:DateOfBirth>19950514</ns55:DateOfBirth>
                            <ns55:Gender>M</ns55:Gender>
                            <ns55:DependentInformation>
                                <ns55:Dependents/>
                            </ns55:DependentInformation>
                            <ns55:Passport>
                                <ns55:PassportNumber>M7704677</ns55:PassportNumber>
                                <ns55:IssueDate>20140819</ns55:IssueDate>
                                <ns55:ExpireDate>20240818</ns55:ExpireDate>
                                <ns62:PostalAddress     xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>.</ns62:AddressLine1>
                                        <ns62:AddressLine2>.</ns62:AddressLine2>
                                        <ns62:AddressLine3>Al Mejadmi Street</ns62:AddressLine3>
                                    </ns62:AddressLine>
                                    <ns62:Country>AE</ns62:Country>
                                </ns62:PostalAddress>
                            </ns55:Passport>
                            <ns55:NationId>463212950550616</ns55:NationId>
                            <ns55:NationIdExpiryDate>02-JAN-1950</ns55:NationIdExpiryDate>
                            <ns55:GovtIssuedID>
                                <ns55:IdentSerialNum>463212950550616</ns55:IdentSerialNum>
                            </ns55:GovtIssuedID>
                            <ns55:Languages>
                                <ns55:PrimaryLanguage>ENG</ns55:PrimaryLanguage>
                            </ns55:Languages>
                            <ns55:Nationality>IN</ns55:Nationality>
                            <ns55:ExpatCountry/>
                            <ns55:IsAlive>N</ns55:IsAlive>
                            <ns55:IsMinor>N</ns55:IsMinor>
                            <ns55:VisaDetails>
                                <ns55:VisaDetail/>
                            </ns55:VisaDetails>
                        </ns55:PersonInformation>
                        <ns62:PostalAddress     xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                            <ns62:AddressLine>
                                <ns62:AddressLine1>Al Ghubaiba</ns62:AddressLine1>
                                <ns62:AddressLine2>.</ns62:AddressLine2>
                                <ns62:AddressLine3>Al Mejadmi Street</ns62:AddressLine3>
                                <ns62:AddressLine4>Al Madam</ns62:AddressLine4>
                            </ns62:AddressLine>
                            <ns62:Country>AE</ns62:Country>
                        </ns62:PostalAddress>
                        <ns64:CustomerType>I</ns64:CustomerType>
                        <ns64:CustomerSegment>NORMAL</ns64:CustomerSegment>
                        <ns57:CustomerStatus    xmlns:ns57="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus">
                            <ns57:CustStatusCode>R</ns57:CustStatusCode>
                            <ns57:StatusDescription>O</ns57:StatusDescription>
                        </ns57:CustomerStatus>
                        <ns64:CIFDetails>
                            <ns64:OpenDate>20171225</ns64:OpenDate>
                            <ns64:CIFStatus>I</ns64:CIFStatus>
                            <ns64:LocalBranch>061</ns64:LocalBranch>
                            <ns64:UtilitiesProvided/>
                        </ns64:CIFDetails>
                        <ns64:IsFrozen>N</ns64:IsFrozen>
                        <ns64:IsCustAddrDiffer>N</ns64:IsCustAddrDiffer>
                        <ns64:AMLDetails>
                            <ns64:AMLFlag/>
                        </ns64:AMLDetails>
                        <ns64:VIPCode/>
                        <ns64:CustomerCategory>RETAIL</ns64:CustomerCategory>
                        <ns64:RiskProfile>AN</ns64:RiskProfile>
                        <ns64:CustomerProfileInformation>
                            <ns64:EmploymentStatus>F</ns64:EmploymentStatus>
                            <ns64:CurrentEmployerInfo>
                                <ns64:Designation/>
                                <ns64:OfficialContactInformation>
                                    <ns66:PhoneNumber   xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"/>
                                    <ns62:PostalAddress     xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                        <ns62:AddressLine/>
                                    </ns62:PostalAddress>
                                    <ns66:FaxNumbers    xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"/>
                                    <ns66:EMailIAddresses   xmlns:ns66="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation">
                                        <ns66:EMailAddress/>
                                    </ns66:EMailIAddresses>
                                </ns64:OfficialContactInformation>
                                <ns64:SalaryDetails/>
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
                                <ns64:EnableFlag>Y</ns64:EnableFlag>
                            </ns64:Channel>
                            <ns64:Channel>
                                <ns64:ChannelName>Phone</ns64:ChannelName>
                                <ns64:EnableFlag>Y</ns64:EnableFlag>
                            </ns64:Channel>
                        </ns64:ChannelAccessFlags>
                        <ns64:TaxInfo/>
                        <ns64:OverLimitDetails/>
                        <ns64:CustomerLiabilities>
                            <ns64:CustomerLiability>
                                <ns64:LiabilityId/>
                            </ns64:CustomerLiability>
                        </ns64:CustomerLiabilities>
                        <ns64:CustomerMiscellaneous>
                            <ns64:CustomerData>
                                <ns64:Data>
                                    <ns64:Value>22256</ns64:Value>
                                </ns64:Data>
                            </ns64:CustomerData>
                            <ns64:CompData>
                                <ns64:Data>
                                    <ns64:Value>1</ns64:Value>
                                </ns64:Data>
                            </ns64:CompData>
                        </ns64:CustomerMiscellaneous>
                        <ns64:KYCInformation>
                            <ns64:IndivisualKYCInformations>
                                <ns64:IndividualKYCInformation>
                                    <ns58:RiskDetails   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">
                                        <ns58:CurrentRisk>
                                            <ns58:RiskClass>AN</ns58:RiskClass>
                                            <ns58:RiskReason/>
                                            <ns58:RiskDate>24-DEC-2022</ns58:RiskDate>
                                            <ns58:Remarks/>
                                        </ns58:CurrentRisk>
                                    </ns58:RiskDetails>
                                    <ns58:OriginCountry     xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">IN</ns58:OriginCountry>
                                    <ns58:UAECentralBankBlacklist   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:UAECentralBankBlacklist>
                                    <ns58:DIBInternalBlacklist  xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:DIBInternalBlacklist>
                                    <ns58:GovernmentEmployee    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:GovernmentEmployee>
                                    <ns58:PEP   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:PEP>
                                    <ns58:CDDCheck  xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:Nationality   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">IN</ns58:Nationality>
                                    <ns58:CountryOfResidence    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">AE</ns58:CountryOfResidence>
                                    <ns58:Occupation    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:PurposeOfAccountDetails   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">11</ns58:PurposeOfAccountDetails>
                                    <ns58:UAECentralBankBlacklist   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:UAECentralBankBlacklist>
                                    <ns58:DIBInternalBlacklist  xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:WorldBankBlacklist    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:GovernmentEmployee    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:NoOfCashTransactions  xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:ValueOfCashTransactions   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:NoOfNonCashTransactions   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:ValueOfNonCashTransactions    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:GCApprovalRequired    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:POAApproved   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:POAApproved>
                                    <ns58:POAHolderResidence    xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:POAHolderNationality  xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"/>
                                    <ns58:UAERulingFamily   xmlns:ns58="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation">N</ns58:UAERulingFamily>
                                </ns64:IndividualKYCInformation>
                            </ns64:IndivisualKYCInformations>
                        </ns64:KYCInformation>
                        <ns64:FATCAInformation>
                            <ns64:IndivisualFATCAInformations>
                                <ns64:IndividualFATCAInformation>
                                    <ns151:Nationality  xmlns:ns151="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation">IN</ns151:Nationality>
                                    <ns151:OriginCountry    xmlns:ns151="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation">IN</ns151:OriginCountry>
                                    <ns151:NonUAEResident   xmlns:ns151="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation">R</ns151:NonUAEResident>
                                    <ns151:FATCACRSTaxDetails   xmlns:ns151="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"/>
                                </ns64:IndividualFATCAInformation>
                            </ns64:IndivisualFATCAInformations>
                        </ns64:FATCAInformation>
                        <ns64:RelationshipAddress>
                            <ns64:IndivisualRelAddInformations>
                                <ns64:IndivisualRelAddInformation>
                                    <ns64:AddType>M</ns64:AddType>
                                    <ns64:HouseType/>
                                    <ns64:Dept/>
                                    <ns64:FlatNo>.</ns64:FlatNo>
                                    <ns64:BuildingName>Al Ghubaiba</ns64:BuildingName>
                                    <ns64:LandMark/>
                                    <ns64:Street>Al Ghubaiba</ns64:Street>
                                    <ns64:POBoxNum>PO BOX 001</ns64:POBoxNum>
                                    <ns64:PinNo/>
                                    <ns64:City>Al Madam</ns64:City>
                                    <ns64:Emirate>9</ns64:Emirate>
                                    <ns64:Country>AE</ns64:Country>
                                    <ns64:MailAddFlag>N</ns64:MailAddFlag>
                                    <ns64:TelephoneNo/>
                                    <ns64:VersionNo/>
                                </ns64:IndivisualRelAddInformation>
                                <ns64:IndivisualRelAddInformation>
                                    <ns64:AddType>C</ns64:AddType>
                                    <ns64:HouseType/>
                                    <ns64:Dept/>
                                    <ns64:FlatNo>.</ns64:FlatNo>
                                    <ns64:BuildingName>.</ns64:BuildingName>
                                    <ns64:LandMark/>
                                    <ns64:Street>Al Mejadmi Street</ns64:Street>
                                    <ns64:POBoxNum/>
                                    <ns64:PinNo/>
                                    <ns64:City>DUBAI</ns64:City>
                                    <ns64:Emirate>2</ns64:Emirate>
                                    <ns64:Country>AE</ns64:Country>
                                    <ns64:MailAddFlag>N</ns64:MailAddFlag>
                                    <ns64:TelephoneNo/>
                                    <ns64:VersionNo/>
                                </ns64:IndivisualRelAddInformation>
                                <ns64:IndivisualRelAddInformation>
                                    <ns64:AddType>P</ns64:AddType>
                                    <ns64:HouseType/>
                                    <ns64:Dept/>
                                    <ns64:FlatNo>.</ns64:FlatNo>
                                    <ns64:BuildingName>.</ns64:BuildingName>
                                    <ns64:LandMark/>
                                    <ns64:Street>Al Mejadmi Street</ns64:Street>
                                    <ns64:POBoxNum>PO BOX 001</ns64:POBoxNum>
                                    <ns64:PinNo/>
                                    <ns64:City>Al Madam</ns64:City>
                                    <ns64:Emirate>9</ns64:Emirate>
                                    <ns64:Country>AE</ns64:Country>
                                    <ns64:MailAddFlag>N</ns64:MailAddFlag>
                                    <ns64:TelephoneNo/>
                                    <ns64:VersionNo/>
                                </ns64:IndivisualRelAddInformation>
                            </ns64:IndivisualRelAddInformations>
                        </ns64:RelationshipAddress>
                        <ns64:IsCustAddrDifferent>Y</ns64:IsCustAddrDifferent>
                        <ns64:FlatNo>.</ns64:FlatNo>
                        <ns64:CRSDetails/>
                        <ns64:CRATInformation>
                            <ns152:ReserveField1/>
                            <ns152:ReserveField2>N</ns152:ReserveField2>
                            <IndividualDetails  xmlns="">
                                <SourceIncome/>
                                <PersonalAccount/>
                                <RelationshipBank/>
                                <MONCASHDEPT/>
                                <AverageAccBalance/>
                            </IndividualDetails>
                        </ns64:CRATInformation>
                    </ns64:CustomerInformation>
                </ns14:CustomerRecord>
            </MessageResponseBody>
        </PreFetchDetailsResponse>"""
        
    import json
    import base64
    response_pre_fetch_offer_details=replace_nulls(xml_to_dict(slot_my_offer_res))
    slot_max_eligible_amount = ""
    slot_max_eligible_amount_temp = ""
    slot_employer_id = ""
    slot_employer_name = ""
    slot_is_employer_name = "true"
    slot_abort = "yes"
    slot_row = []
    slot_msg = ""
    slot_sia_offer_details = {}
    slot_sia_offer = "no"
    slot_NationId = ""
    
    
    if get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTW00000000":
        temp = get_value_of(response_pre_fetch_offer_details, "OfferInformation") if type(get_value_of(response_pre_fetch_offer_details, "OfferInformation")) == list else [get_value_of(response_pre_fetch_offer_details, "OfferInformation")]
    
        if temp:
            for offer in temp:
                if offer["OfferType"] == "SIA":
                    slot_sia_offer_details = offer
                    slot_sia_offer = "yes"
                    break
    
            if slot_sia_offer_details:
    
                print("slot_sia_offer_details ==> ", slot_sia_offer_details)
    
                slot_employer_name = slot_sia_offer_details.get("EMPLOYER_DESC")
                slot_abort = "no"
                slot_max_eligible_amount = str(slot_sia_offer_details.get("RField2")) if slot_sia_offer_details.get("RField2") else "0"
                slot_max_eligible_amount_temp = customize_amount(slot_max_eligible_amount)
                slot_payment_amount_choice = slot_max_eligible_amount
                slot_employer_id = slot_sia_offer_details.get("EMPLOYER_CODE") if slot_sia_offer_details.get("EMPLOYER_CODE") else ""
                slot_acc_num = slot_sia_offer_details.get("RField4")
                slot_1438_salary = slot_sia_offer_details.get("RField1")
                slot_NationId = get_value_of(response_pre_fetch_offer_details,"NationId")
                if slot_employer_name:
                    pass 
                else:
                    slot_employer_id = ""
                    slot_is_employer_name = "false"
            else:
                slot_txn_log_to_producer = log_stage("Final Response", "Unsuccessful Transaction", "Validation Failure: No SIA Offer Available" + f" :  {slot_sia_initiation_channel}")
    
        else:
            slot_txn_log_to_producer = log_stage("Final Response", "Unsuccessful Transaction", "Validation Failure: No SIA Offer Available" + f" :  {slot_sia_initiation_channel}")
                
    elif get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode") == "GTWSTL00023":
        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: No SIA Offer Available" + f" :  {slot_sia_initiation_channel}")
    else:
        slot_sia_offer = "error"
        slot_status_code = str(get_value_of(response_pre_fetch_offer_details,"ReturnCodeDetails").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Pre Fetch Service API Invalid Response StatusCode - {slot_status_code}" + f" :  {slot_sia_initiation_channel}")
