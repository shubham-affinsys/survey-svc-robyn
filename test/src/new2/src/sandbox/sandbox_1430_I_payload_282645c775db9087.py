def run():
    global slot_current_date
    global slot_current_datetime
    global slot_1430_TransactionAmount
    global slot_max_eligible_amount
    global slot_temp_branch
    global slot_request_1430
    global slot_iban_num
    global slot_employer_name
    global slot_employer_name
    global slot_user_cif
    global slot_country
    global slot_country
    global slot_CustomerType
    global slot_CustomerSegment
    global slot_CustomerType
    global slot_user_cif
    global slot_temp_branch
    global slot_FullName
    global slot_address
    global slot_rmn_contry_code
    global slot_email
    global slot_iban_num
    global slot_FullName
    global slot_1430_TransactionAmount
    global slot_current_datetime
    global slot_code
    global slot_segment_type
    global slot_scheme_type
    global slot_productcode
    global slot_1430_TransactionAmount
    global slot_productcategory
    global slot_current_date
    global slot_employer_id
    global slot_DateOfJoining
    global slot_UAEResidentSince
    global slot_1449_rfield2
    global slot_prevalidate_requestId
    global slot_1430_Reserved4
    global slot_MonthlySalary
    global slot_aff_sales_code
    global slot_aff_promo_code
    from datetime import datetime
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    slot_1430_TransactionAmount = slot_max_eligible_amount
    slot_temp_branch = slot_iban_num[8:11]
    
    slot_rmn_contry_code = channel_id
    
    paylaod_1430 = f"""
    <pfp:PFPostTransferRequest xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
        <pfp:MessageRequestHeader>
            <mes:ServiceId>1430</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <mes:Language>Canonical</mes:Language>
            <DigitalSignature/>
        </pfp:MessageRequestHeader>
        <pfp:MessageRequestBody>
            <pfp:PostTransferReqDetails>
                <cus:CustomerRecord>
                    <cus2:CustomerInformation>
                        <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                        <per:PersonInformation>
                            <per:Nationality>{slot_country}</per:Nationality>
                            <per:NationalityCode>{slot_country}</per:NationalityCode>
                        </per:PersonInformation>
                        <cus2:CustomerType>{slot_CustomerType}</cus2:CustomerType>
                        <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
                    </cus2:CustomerInformation>
                </cus:CustomerRecord>
                <pfp:ServiceCode>DPASYSTEM</pfp:ServiceCode>
                <pfp:ExternalRefernceNumber>{req_id}</pfp:ExternalRefernceNumber>
                <pfp:CustomerType>{slot_CustomerType}</pfp:CustomerType>
                <pfp:CustomerNumber>{slot_user_cif}</pfp:CustomerNumber>
                <pfp:CustomerBranch>{slot_temp_branch}</pfp:CustomerBranch>
                <pfp:CustomerName>{slot_FullName}</pfp:CustomerName>
                <pfp:CustomerAddress>{slot_address}</pfp:CustomerAddress>
                <pfp:CustomerMobile>{slot_rmn_contry_code}</pfp:CustomerMobile>
                <pfp:CustomerEmail>{slot_email}</pfp:CustomerEmail>
                <pfp:InternationalBankAccountNumber>{slot_iban_num}</pfp:InternationalBankAccountNumber>
                <pfp:InternationalBankAccountNumberTitle>{slot_FullName}</pfp:InternationalBankAccountNumberTitle>
                <pfp:TransactionAmount>{slot_1430_TransactionAmount}</pfp:TransactionAmount>
                <pfp:TransactionDateTime>{slot_current_datetime}</pfp:TransactionDateTime>
                <pfp:LOSProductID>{slot_code}</pfp:LOSProductID>
                <pfp:BankCode>1</pfp:BankCode>
                <pfp:SegmentType>{slot_segment_type}</pfp:SegmentType>
                <pfp:SchemeType>{slot_scheme_type}</pfp:SchemeType>
                <pfp:ProductCode>{slot_productcode}</pfp:ProductCode>
                <pfp:CurrencyCode>AED</pfp:CurrencyCode>
                <pfp:TotalAssetValue>{slot_1430_TransactionAmount}</pfp:TotalAssetValue>
                <pfp:InsuranceAmount>0</pfp:InsuranceAmount>
                <pfp:MaintenanceCost>0</pfp:MaintenanceCost>
                <pfp:ServiceTaxAmount>0</pfp:ServiceTaxAmount>
                <pfp:ProductCategory>{slot_productcategory}</pfp:ProductCategory>
                <pfp:ChannelCode>DPA</pfp:ChannelCode>
                <pfp:ChannelBranchCode>998</pfp:ChannelBranchCode>
                <pfp:ChannelRoleID>CSO</pfp:ChannelRoleID>
                <pfp:DirectSourcingAgentEmailID>crm3@dib.ae</pfp:DirectSourcingAgentEmailID>
                <pfp:RequestDate>{slot_current_date}</pfp:RequestDate>
                <pfp:TransactionType>CreditCardForSalaryTransferTransaction</pfp:TransactionType>
                <pfp:ChannelIdentifier>7</pfp:ChannelIdentifier>
                <pfp:ConsentFlag>1</pfp:ConsentFlag>
                <pfp:EmployerCode>{slot_employer_id}</pfp:EmployerCode>
                <pfp:EmployerName>slot_employer_name</pfp:EmployerName>
                <pfp:DateOfJoining>{slot_DateOfJoining}</pfp:DateOfJoining>
                <pfp:EmbossedName></pfp:EmbossedName>
                <pfp:UAEResidentSince>{slot_UAEResidentSince}</pfp:UAEResidentSince>
                <pfp:EKSkywardNumber/>
                <pfp:Reserved1>{slot_1449_rfield2}</pfp:Reserved1>
                <pfp:Reserved2>{slot_prevalidate_requestId}</pfp:Reserved2>
                <pfp:Reserved3></pfp:Reserved3>
                <pfp:Reserved4>{slot_1430_Reserved4}</pfp:Reserved4>
                <pfp:CCSTL>
                    <pfp:isSalChanged>N</pfp:isSalChanged>
                    <pfp:isempChanged>N</pfp:isempChanged>
                    <pfp:additionalRequestField6>slot_employer_name</pfp:additionalRequestField6>
                    <pfp:ValidateDecision>APPROVE</pfp:ValidateDecision>
                    <pfp:Salary>
                        <pfp:Amount>{slot_MonthlySalary}</pfp:Amount>
                    </pfp:Salary>
                </pfp:CCSTL>
                <pfp:SalesCode>{slot_aff_sales_code}</pfp:SalesCode>
                <pfp:PromoCode>{slot_aff_promo_code}</pfp:PromoCode>
            </pfp:PostTransferReqDetails>
        </pfp:MessageRequestBody>
    </pfp:PFPostTransferRequest>
    """
    
    print(slot_employer_name)
    paylaod_1430=xml_preprocess(paylaod_1430)
    paylaod_1430 = paylaod_1430.replace("slot_employer_name",slot_employer_name)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_request_1430=str(DigitalSignatureClient3(paylaod_1430,privkey))
    
    
       
