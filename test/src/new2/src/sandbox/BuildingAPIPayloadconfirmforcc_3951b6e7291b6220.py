def run():
    global slot_current_date
    global slot_current_datetime
    global slot_temp_branc
    global slot_temp_branch_code
    global slot_cheque_required
    global slot_request_1516
    global slot_iban_num
    global slot_country
    global slot_cheque_required
    global slot_user_cif
    global slot_user_last_name
    global slot_user_first_name
    global slot_user_primary_lang
    global slot_country
    global slot_country
    global slot_CustomerSegment
    global slot_CustomerType
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_name_on_card
    global slot_productcode
    global slot_user_credit_limit
    global slot_skywards_number
    global slot_rmn
    global slot_email
    global slot_payment_preference
    global slot_iban_num
    global slot_FullName
    global slot_code
    global slot_segment_type
    global slot_scheme_type
    global slot_productcategory
    global slot_employer_id
    global slot_employer_name
    global slot_DateOfJoining
    global slot_UAEResidentSince
    global slot_1449_rfield2
    global slot_1449_rfield1
    global slot_ccstl_dsa_number
    global slot_1430_Reserved5
    global slot_1430_Reserved1
    global slot_employer_id
    global slot_employer_name
    global slot_cheque_required
    # 1516 Request for Referal case
    
    
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    slot_temp_branc = ""
    #slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
    slot_temp_branch_code = slot_iban_num[8:11]
    
    slot_cheque_required = "Y"
    
    if slot_country == "AE":
        slot_cheque_required = "N"
    
    payload_1516 = f"""
    <com:CompositeInstantCardIssueRequest xmlns:com="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance"
       xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
       xmlns:com1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
       xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
       xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
       xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
       xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
       xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
       xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
       xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
       xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
       xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
       xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication"
       xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
       xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
       xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
       xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
       xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
       xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
       xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
       <com:MessageRequestHeader>
          <mes:ServiceId>1516</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
          <mes:Language>Canonical</mes:Language>
          <DigitalSignature/>
       </com:MessageRequestHeader>
       <com:MessageRequestBody>
          <cus:CustomerRecord>
             <cus1:CustomerIdentification>
                <cus1:CustomerLoginName></cus1:CustomerLoginName>
                <cus1:CustomerLoginId></cus1:CustomerLoginId>
                <cus1:CustomerRole></cus1:CustomerRole>
             </cus1:CustomerIdentification>
             <cus2:CustomerInformation>
                <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                <per:PersonInformation>
                   <per:PersonName>
                      <per:LastName>{slot_user_last_name}</per:LastName>
                      <per:FirstName>{slot_user_first_name}</per:FirstName>
                   </per:PersonName>
                   <per:Languages>
                      <per:PrimaryLanguage>{slot_user_primary_lang}</per:PrimaryLanguage>
                   </per:Languages>
                   <per:Nationality>{slot_country}</per:Nationality>
                   <per:NationalityCode>{slot_country}</per:NationalityCode>
                </per:PersonInformation>
                <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
                <cus2:CustomerType>{slot_CustomerType}</cus2:CustomerType>
             </cus2:CustomerInformation>
          </cus:CustomerRecord>
          <com:RequestDetails>
             <com:ApplicationID>{slot_FinnOneAPSID}</com:ApplicationID>
              <com:OldApplicationID>{slot_OldApplicationID}</com:OldApplicationID>
             <com:EmbossedName>{slot_name_on_card}</com:EmbossedName>
             <com:CardProductCode>{slot_productcode}</com:CardProductCode>
             <com:CardLimit>{slot_user_credit_limit}</com:CardLimit>
             <com:EKSkywardNumber>{slot_skywards_number}</com:EKSkywardNumber>
             <com:EKMobileNumber>{slot_rmn}</com:EKMobileNumber>
             <com:EKEmailID>{slot_email}</com:EKEmailID>
             <com:ReferenceName1/>
             <com:ReferencePhone1/>
             <com:ReferenceName2/>
             <com:ReferencePhone2/>
             <com:DebitPaymentOption>{slot_payment_preference}</com:DebitPaymentOption>
             <com:InternationalBankAccountNumber>{slot_iban_num}</com:InternationalBankAccountNumber>
             <com:InternationalBankAccountNumberTitle>{slot_FullName}</com:InternationalBankAccountNumberTitle>
             <com:LOSProductID>{slot_code}</com:LOSProductID>
             <com:SegmentType>{slot_segment_type}</com:SegmentType>
             <com:SchemeType>{slot_scheme_type}</com:SchemeType>
             <com:ProductCategory>{slot_productcategory}</com:ProductCategory>
             <com:BankCode>1</com:BankCode>
             <com:EmployerCode>{slot_employer_id}</com:EmployerCode>
             <com:EmployerName>{slot_employer_name}</com:EmployerName>
             <com:DateOfJoining>{slot_DateOfJoining}</com:DateOfJoining>
             <com:UAEResidentSince>{slot_UAEResidentSince}</com:UAEResidentSince>
             <com:Reserved1>{slot_1449_rfield2}</com:Reserved1>
             <com:Reserved2>{slot_1449_rfield1}</com:Reserved2>
             <com:Reserved3>{slot_ccstl_dsa_number}</com:Reserved3>
             <com:Reserved5>{slot_1430_Reserved5}</com:Reserved5>
          </com:RequestDetails>
          <twof:TwoFactorAuthentication>
             <twof:SecurityQuestion>
                <twof:QuestionIdentifier/>
             </twof:SecurityQuestion>
             <twof:SecurityAnswer>
                <twof:AnswerHash/>
             </twof:SecurityAnswer>
          </twof:TwoFactorAuthentication>
          <com:OTPReqDetails>
             <com:MobileNumber></com:MobileNumber>
             <com:OTPValue></com:OTPValue>
          </com:OTPReqDetails>
          <com:ChannelIdentifier>7</com:ChannelIdentifier>
          <com:OTPValidationRequired>N</com:OTPValidationRequired>
          <com:SecurityQuestionRequired>N</com:SecurityQuestionRequired>
          <com:ServiceCode>DPASYSTEM</com:ServiceCode>
          <com:TransactionType>CreditCardForSalaryTransferTransaction</com:TransactionType>
          <com:TransferType>{slot_1430_Reserved1}</com:TransferType>
          <com:SMSNotification/>
          <com:EmployerID>{slot_employer_id}</com:EmployerID>
          <com:EmployerDesc>{slot_employer_name}</com:EmployerDesc>
          <com:ChannelCode>DPA</com:ChannelCode>
          <com:ChannelBranchCode>998</com:ChannelBranchCode>
          <com:ChannelRoleID>CSO</com:ChannelRoleID>
          <com:DirectSourcingAgentEmailID>crm3@dib.ae</com:DirectSourcingAgentEmailID>
          <com:UserID>DPAUSER</com:UserID>
          <com:eChequeFlag>{slot_cheque_required}</com:eChequeFlag>
       </com:MessageRequestBody>
    </com:CompositeInstantCardIssueRequest>
    """
    
    payload_1516=xml_preprocess(payload_1516)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_request_1516=str(DigitalSignatureClient3(payload_1516,privkey))
