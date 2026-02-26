def run():
    global slot_temp_branch
    global slot_current_date
    global slot_current_datetime
    global slot_payment_amount_choice_temp
    global slot_SalaryAmount_first
    global slot_SalaryDate_first
    global slot_SalaryAmount_second
    global slot_SalaryDate_second
    global slot_SalaryAmount_third
    global slot_SalaryDate_third
    global slot_address
    global slot_1443_payload
    global slot_iban_num
    global slot_SalaryAmount_list
    global slot_SalaryDate_list
    global slot_SalaryAmount_list
    global slot_SalaryDate_list
    global slot_SalaryAmount_list
    global slot_SalaryDate_list
    global slot_payment_amount_choice
    global slot_address
    global slot_user_cif
    global slot_country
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
    global slot_payment_amount_choice_temp
    global slot_current_datetime
    global slot_LOSProductID
    global slot_segment_type
    global slot_scheme_type
    global slot_tenor_code
    global slot_ProductCode
    global slot_payment_amount_choice_temp
    global slot_current_date
    global slot_FirstInstallmentStartDate
    global slot_profit_rate
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_profit_rate
    global slot_current_date
    global slot_productcategory
    global slot_current_date
    global slot_producttype
    global slot_employer_id
    global slot_employer_name
    global slot_DateOfJoining
    global slot_UAEResidentSince
    global slot_loan_purpose
    global slot_SalaryAmount_first
    global slot_SalaryDate_first
    global slot_SalaryAmount_second
    global slot_SalaryDate_second
    global slot_SalaryAmount_third
    global slot_SalaryDate_third
    global slot_aff_sales_code
    global slot_aff_promo_code
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_temp_branch = slot_iban_num[8:11]
    
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
    
    slot_SalaryAmount_first=slot_SalaryAmount_list[0]
    slot_SalaryDate_first=slot_SalaryDate_list[0]
    
    slot_SalaryAmount_second=slot_SalaryAmount_list[1]
    slot_SalaryDate_second=slot_SalaryDate_list[1]
    
    slot_SalaryAmount_third=slot_SalaryAmount_list[2]
    slot_SalaryDate_third=slot_SalaryDate_list[2]
    
    slot_address = slot_address.replace("&","&amp;")
    
    # slot_salary = sorted(slot_SalaryAmount_list[0:3])[0]
    # print("Lowest lowest of last three months salary", slot_salary)
    
    payload_1443 = f"""
    <pfp:PFPostTransferRequest xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation" xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
       <pfp:MessageRequestHeader>
          <mes:ServiceId>1443</mes:ServiceId>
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
                      <per:NameAddressType>Billing</per:NameAddressType>
                      <per:NationalityCode>{slot_country}</per:NationalityCode>
                   </per:PersonInformation>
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
             <pfp:TransactionAmount>{slot_payment_amount_choice_temp}</pfp:TransactionAmount>
             <pfp:TransactionCode>2001</pfp:TransactionCode>
             <pfp:TransactionNarration>DPA ONLINE TRANSACTION _ NBC</pfp:TransactionNarration>
             <pfp:TransactionDateTime>{slot_current_datetime}</pfp:TransactionDateTime>
             <pfp:LOSProductID>{slot_LOSProductID}</pfp:LOSProductID>
             <pfp:BankCode>1</pfp:BankCode>
             <pfp:NBCKey>1129%10786%2001</pfp:NBCKey>
             <pfp:SegmentType>{slot_segment_type}</pfp:SegmentType>
             <pfp:SchemeType>{slot_scheme_type}</pfp:SchemeType>
             <pfp:TenorValue>{slot_tenor_code}</pfp:TenorValue>
             <pfp:ProductCode>{slot_ProductCode}</pfp:ProductCode>
             <pfp:CurrencyCode>AED</pfp:CurrencyCode>
             <pfp:TotalAssetValue>{slot_payment_amount_choice_temp}</pfp:TotalAssetValue>
             <pfp:InsuranceAmount>0</pfp:InsuranceAmount>
             <pfp:MaintenanceCost>0</pfp:MaintenanceCost>
             <pfp:DownPaymentAmount>0</pfp:DownPaymentAmount>
             <pfp:FinanceStartDate>{slot_current_date}</pfp:FinanceStartDate>
             <pfp:FirstInstallmentStartDate>{slot_FirstInstallmentStartDate}</pfp:FirstInstallmentStartDate>
             <pfp:ProfitRate>{slot_profit_rate}</pfp:ProfitRate>
             <pfp:ServiceTaxAmount>0</pfp:ServiceTaxAmount>
             <pfp:GraceFlag>Y</pfp:GraceFlag>
             <pfp:SupplierGracePeriod>{slot_SupplierGracePeriod}</pfp:SupplierGracePeriod>
             <pfp:SupplierGraceFrequency>D</pfp:SupplierGraceFrequency>
             <pfp:CustomerGracePeriod>{slot_CustomerGracePeriod}</pfp:CustomerGracePeriod>
             <pfp:CustomerGraceFrequency>D</pfp:CustomerGraceFrequency>
             <pfp:GraceRate>{slot_profit_rate}</pfp:GraceRate>
             <pfp:BalloonPaymentAmount>0</pfp:BalloonPaymentAmount>
             <pfp:ReComputeIRR>Y</pfp:ReComputeIRR>
             <pfp:ProfitStartDate>{slot_current_date}</pfp:ProfitStartDate>
             <pfp:Frequency>M</pfp:Frequency>
             <pfp:ProductCategory>{slot_productcategory}</pfp:ProductCategory>
             <pfp:ChannelCode>DPA</pfp:ChannelCode>
             <pfp:ChannelBranchCode>998</pfp:ChannelBranchCode>
             <pfp:ChannelRoleID>CSO</pfp:ChannelRoleID>
             <pfp:DirectSourcingAgentEmailID>crm3@dib.ae</pfp:DirectSourcingAgentEmailID>
             <pfp:UserID>DPAUSER</pfp:UserID>
             <pfp:RequestDate>{slot_current_date}</pfp:RequestDate>
             <pfp:TransactionType>PersonalFinanceForSTLTransaction</pfp:TransactionType>
             <pfp:ChannelIdentifier>7</pfp:ChannelIdentifier>
             <pfp:ProductType>{slot_producttype}</pfp:ProductType>
             <pfp:ConsentFlag>1</pfp:ConsentFlag>
             <pfp:EmployerCode>{slot_employer_id}</pfp:EmployerCode>
             <pfp:EmployerName>{slot_employer_name}</pfp:EmployerName>
             <pfp:DateOfJoining>{slot_DateOfJoining}</pfp:DateOfJoining>
             <pfp:UAEResidentSince>{slot_UAEResidentSince}</pfp:UAEResidentSince>
             <pfp:JourneyVersion>PFSTL2</pfp:JourneyVersion>
             <pfp:LoanPurpose>{slot_loan_purpose}</pfp:LoanPurpose>
             <pfp:SalaryDetails>
                <pfp:Salary>
                   <pfp:SalaryAmount>{slot_SalaryAmount_first}</pfp:SalaryAmount>
                   <pfp:SalaryDate>{slot_SalaryDate_first}</pfp:SalaryDate>
                </pfp:Salary>
                <pfp:Salary>
                   <pfp:SalaryAmount>{slot_SalaryAmount_second}</pfp:SalaryAmount>
                   <pfp:SalaryDate>{slot_SalaryDate_second}</pfp:SalaryDate>
                </pfp:Salary>
                <pfp:Salary>
                   <pfp:SalaryAmount>{slot_SalaryAmount_third}</pfp:SalaryAmount>
                   <pfp:SalaryDate>{slot_SalaryDate_third}</pfp:SalaryDate>
                </pfp:Salary>
                <pfp:isSalChanged>N</pfp:isSalChanged>
                <pfp:Remarks/>
             </pfp:SalaryDetails>
             <pfp:SalesCode>{slot_aff_sales_code}</pfp:SalesCode>
             <pfp:PromoCode>{slot_aff_promo_code}</pfp:PromoCode>
          </pfp:PostTransferReqDetails>
       </pfp:MessageRequestBody>
    </pfp:PFPostTransferRequest>
    """
    
    
    
    
    # payload_1443=xml_preprocess(payload_1443)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_1443_payload=str(DigitalSignatureClient3(payload_1443,privkey))
