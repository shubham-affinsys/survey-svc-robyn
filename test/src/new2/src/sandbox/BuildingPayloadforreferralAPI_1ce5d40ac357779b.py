def run():
    global slot_current_date
    global slot_current_datetime
    global slot_quantity
    global slot_temp_branch_code
    global slot_cheque_required
    global slot_confirm_service_request
    global slot_iban_num
    global slot_country
    global slot_cheque_required
    global slot_payment_amount_choice_temp
    global slot_user_cif
    global slot_rmn_contry_code
    global slot_cheque_required
    global slot_SalaryAmount
    global slot_SalaryDate
    global slot_payment_amount_choice_temp
    global slot_user_cif
    global slot_user_cif
    global slot_CustomerSegment
    global slot_CustomerType
    global slot_OldApplicationID
    global slot_FinnOneAPSID
    global slot_CustomerType
    global slot_user_cif
    global slot_temp_branch_code
    global slot_FullName
    global slot_address
    global slot_rmn_contry_code
    global slot_email
    global slot_user_primary_lang
    global slot_iban_num
    global slot_FullName
    global slot_payment_amount_choice_temp
    global slot_current_datetime
    global slot_LOSProductID
    global slot_segment_type
    global slot_scheme_type
    global slot_tenor_code
    global slot_productcode
    global slot_payment_amount_choice_temp
    global slot_current_date
    global slot_profit_rate
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_profit_rate
    global slot_current_date
    global slot_productcategory
    global slot_current_date
    global slot_employer_id
    global slot_employer_name
    global slot_DateOfJoining
    global slot_UAEResidentSince
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    slot_quantity= str(math.trunc(float(slot_payment_amount_choice_temp)//10))
    slot_temp_branch_code = slot_iban_num[8:11]
    slot_cheque_required = "Y"
    
    if slot_country == "AE":
        slot_cheque_required = "N"
    
    # print("slot_quantity ==>",slot_quantity)
    
    referral_service = f"""<pfp:PFPostTransferConfirmationRequest xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:con1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" xmlns:fin="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
       <pfp:MessageRequestHeader>
          <mes:ServiceId>1437</mes:ServiceId>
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
                <cus1:CustomerIdentification>
                   <cus1:CustomerLoginName>dibuat5008</cus1:CustomerLoginName>
                   <cus1:CustomerLoginId>{slot_user_cif}</cus1:CustomerLoginId>
                   <cus1:CustomerRole>2</cus1:CustomerRole>
                </cus1:CustomerIdentification>
                <cus2:CustomerInformation>
                   <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                   <per:PersonInformation>
                      <per:PersonName>
                         <per:LastName>name</per:LastName>
                         <per:FirstName>test</per:FirstName>
                      </per:PersonName>
                      <per:Languages>
                         <per:PrimaryLanguage>ENG</per:PrimaryLanguage>
                      </per:Languages>
                   </per:PersonInformation>
                   <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
                   <cus2:CustomerType>{slot_CustomerType}</cus2:CustomerType>
                </cus2:CustomerInformation>
             </cus:CustomerRecord>
             <pfp:ServiceCode>DPASYSTEM</pfp:ServiceCode>
             <pfp:ExternalRefernceNumber>{req_id}</pfp:ExternalRefernceNumber>
             <pfp:OldApplicationID>{slot_OldApplicationID}</pfp:OldApplicationID>
             <pfp:BankReferenceNumber>{slot_FinnOneAPSID}</pfp:BankReferenceNumber>
             <pfp:NBCTransactionReferenceNumber/>
             <pfp:CustomerType>{slot_CustomerType}</pfp:CustomerType>
             <pfp:CustomerNumber>{slot_user_cif}</pfp:CustomerNumber>
             <pfp:CustomerBranch>{slot_temp_branch_code}</pfp:CustomerBranch>
             <pfp:CustomerName>{slot_FullName}</pfp:CustomerName>
             <pfp:CustomerAddress>{slot_address}</pfp:CustomerAddress>
             <pfp:CustomerMobile>{slot_rmn_contry_code}</pfp:CustomerMobile>
             <pfp:CustomerEmail>{slot_email}</pfp:CustomerEmail>
             <pfp:CustomerLanguage>{slot_user_primary_lang}</pfp:CustomerLanguage>
             <pfp:InternationalBankAccountNumber>{slot_iban_num}</pfp:InternationalBankAccountNumber>
             <pfp:InternationalBankAccountNumberTitle>{slot_FullName}</pfp:InternationalBankAccountNumberTitle>
             <pfp:TransactionAmount>{slot_payment_amount_choice_temp}</pfp:TransactionAmount>
             <pfp:TransactionCode>2002</pfp:TransactionCode>
             <pfp:TransactionNarration>DPA ONLINE TRANSACTION - NBC</pfp:TransactionNarration>
             <pfp:TransactionDateTime>{slot_current_datetime}</pfp:TransactionDateTime>
             <pfp:LOSProductID>{slot_LOSProductID}</pfp:LOSProductID>
             <pfp:CoreBankingProductID/>
             <pfp:BankCode>1</pfp:BankCode>
             <pfp:NBCKey>1129%10786%2002</pfp:NBCKey>
             <pfp:SegmentType>{slot_segment_type}</pfp:SegmentType>
             <pfp:SchemeType>{slot_scheme_type}</pfp:SchemeType>
             <TenorValue>{slot_tenor_code}</TenorValue>
             <pfp:ProductCode>{slot_productcode}</pfp:ProductCode>
             <pfp:CurrencyCode>AED</pfp:CurrencyCode>
             <pfp:TotalAssetValue>{slot_payment_amount_choice_temp}</pfp:TotalAssetValue>
             <pfp:InsuranceAmount>0</pfp:InsuranceAmount>
             <pfp:MaintenanceCost>0</pfp:MaintenanceCost>
             <pfp:DownPaymentAmount>0</pfp:DownPaymentAmount>
             <pfp:FinanceStartDate>{slot_current_date}</pfp:FinanceStartDate>
             <pfp:FirstInstallmentStartDate>20221227</pfp:FirstInstallmentStartDate>
             <ProfitRate>{slot_profit_rate}</ProfitRate>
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
             <pfp:LOSBranchID/>
             <pfp:ChannelCode>DPA</pfp:ChannelCode>
             <pfp:ChannelBranchCode>998</pfp:ChannelBranchCode>
             <pfp:ChannelRoleID>CSO</pfp:ChannelRoleID>
             <pfp:DirectSourcingAgentEmailID>crm3@dib.ae</pfp:DirectSourcingAgentEmailID>
             <pfp:UserID>DPAUSER</pfp:UserID>
             <pfp:RequestDate>{slot_current_date}</pfp:RequestDate>
             <pfp:SukukStartSerialNumber/>
             <pfp:SukukEndSerialNumber/>
             <pfp:SukukNumber/>
             <pfp:BulkPurchaseReceiptNumber/>
             <pfp:BulkPurchaseRemainingBalance/>
             <pfp:BulkPurchaseExpiryDate/>
             <pfp:OfferIdentifier/>
             <pfp:EmployerCode>{slot_employer_id}</pfp:EmployerCode>
             <pfp:EmployerName>{slot_employer_name}</pfp:EmployerName>
             <pfp:DateOfJoining>{slot_DateOfJoining}</pfp:DateOfJoining>
             <pfp:UAEResidentSince>{slot_UAEResidentSince}</pfp:UAEResidentSince>
             <pfp:AdditionalIncome>N</pfp:AdditionalIncome>""" + reqstr1 + f"""
             <con1:CreateContract>
                <con1:Udf_Details>
                   <con1:Field_Name>COMM_MEASURE_UNIT</con1:Field_Name>
                   <con1:Field_Value>BONDS</con1:Field_Value>
                </con1:Udf_Details>
                <con1:Udf_Details>
                   <con1:Field_Name>COMM_UNIT_PRICE</con1:Field_Name>
                   <con1:Field_Value>10</con1:Field_Value>
                </con1:Udf_Details>
                <con1:GoodsDetails>
                   <con1:AssetDetails>
                      <con1:AssetSeqNo>1</con1:AssetSeqNo>
                      <con1:AssetStatus>Y</con1:AssetStatus>
                      <con1:AssetFinanceAmount>{slot_payment_amount_choice_temp}</con1:AssetFinanceAmount>
                      <con1:Description>NATIONAL BONDS -</con1:Description>
                   </con1:AssetDetails>
                   <con1:ApplicationDetails>
                      <con1:Vendor_Code>0000099</con1:Vendor_Code>
                      <con1:Downpayment>0</con1:Downpayment>
                   </con1:ApplicationDetails>
                   <con1:BrandCode>99</con1:BrandCode>
                   <con1:Quantity/>
                   <con1:Del_Loc/>
                   <con1:DelDate/>
                </con1:GoodsDetails>
             </con1:CreateContract>
                <pfp:ReferenceNumber>{req_id}</pfp:ReferenceNumber>
                <pfp:CustomerNumber>{slot_user_cif}</pfp:CustomerNumber>
                <pfp:Language>Canonical</pfp:Language>
                <pfp:MobileNumber>{slot_rmn_contry_code}</pfp:MobileNumber>
             <pfp:TransactionType>PreapprovedPersonalFinanceSTLTopUpTransaction</pfp:TransactionType>
             <pfp:ChannelIdentifier>7</pfp:ChannelIdentifier>
             <pfp:eChequeFlag>{slot_cheque_required}</pfp:eChequeFlag>
             <pfp:JourneyVersion>PFSTLTOPUP2</pfp:JourneyVersion>
             <pfp:SalaryAmount/>
             <pfp:SalaryDetails>
                <pfp:Salary>
                   <pfp:SalaryAmount>{slot_SalaryAmount}</pfp:SalaryAmount>
                   <pfp:SalaryDate>{slot_SalaryDate}</pfp:SalaryDate>
                </pfp:Salary>
                <pfp:isSalChanged>N</pfp:isSalChanged>
                <pfp:Remarks/>
             </pfp:SalaryDetails>
          </pfp:PostTransferReqDetails>
       </pfp:MessageRequestBody>
    </pfp:PFPostTransferConfirmationRequest>"""
    
    #xml=xml_preprocess(review_service)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_confirm_service_request=str(DigitalSignatureClient3(referral_service,privkey))
    # print("_------------------------>",slot_get_offer_request)
    
    
