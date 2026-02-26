def run():
    global slot_current_date
    global slot_current_datetime
    global slot_quantity
    global slot_cheque_required
    global slot_confirm_service_request
    global slot_country
    global slot_cheque_required
    global slot_user_cif
    global slot_CustomerSegment
    global slot_OldApplicationID
    global slot_FinnOneAPSID
    global slot_CustomerType
    global slot_user_cif
    global slot_temp_branch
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
    global slot_payment_amount_choice_temp
    global slot_current_date
    global slot_profit_rate
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_profit_rate
    global slot_current_date
    global slot_productcategory
    global slot_current_date
    global slot_payment_amount_choice_temp
    global slot_quantity
    global slot_MonthlySalary
    global slot_SalaryAmount_first
    global slot_SalaryDate_first
    global slot_SalaryAmount_second
    global slot_SalaryDate_second
    global slot_SalaryAmount_third
    global slot_SalaryDate_third
    global slot_cheque_required
    global slot_employer_id
    global slot_employer_name
    global slot_DateOfJoining
    global slot_UAEResidentSince
    global slot_payment_amount_choice_temp
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    slot_quantity= str(math.trunc(float(slot_payment_amount_choice_temp)//10))
    slot_cheque_required = "Y"
    
    if slot_country == "AE":
        slot_cheque_required = "N"
    
    # print("slot_quantity ==>",slot_quantity)
    
    referral_service = f"""<PFPostTransferConfirmationRequest
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageRequestHeader>
            <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1446</ServiceId>
            <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
            <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ServiceProviderId>
            <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
            <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
            <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
            <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
            <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
            <DigitalSignature/>
        </MessageRequestHeader>
        <MessageRequestBody>
            <PostTransferReqDetails>
                <CustomerRecord
                    xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
                    <CustomerInformation
                        xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
                        <CustomerId>{slot_user_cif}</CustomerId>
                        <PersonInformation
                            xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                            <NameAddressType>Billing</NameAddressType>
                        </PersonInformation>
                        <CustomerSegment>{slot_CustomerSegment}</CustomerSegment>
                    </CustomerInformation>
                </CustomerRecord>
                <ServiceCode>DPASYSTEM</ServiceCode>
                <ExternalRefernceNumber>{req_id}</ExternalRefernceNumber>
                <OldApplicationID>{slot_OldApplicationID}</OldApplicationID>
                <BankReferenceNumber>{slot_FinnOneAPSID}</BankReferenceNumber>
                <NBCTransactionReferenceNumber/>
                <CustomerType>{slot_CustomerType}</CustomerType>
                <CustomerNumber>{slot_user_cif}</CustomerNumber>
                <CustomerBranch>{slot_temp_branch}</CustomerBranch>
                <CustomerName>{slot_FullName}</CustomerName>
                <CustomerAddress>{slot_address}</CustomerAddress>
                <CustomerMobile>{slot_rmn_contry_code}</CustomerMobile>
                <CustomerEmail>{slot_email}</CustomerEmail>
                <CustomerLanguage>{slot_user_primary_lang}</CustomerLanguage>
                <InternationalBankAccountNumber>{slot_iban_num}</InternationalBankAccountNumber>
                <InternationalBankAccountNumberTitle>{slot_FullName}</InternationalBankAccountNumberTitle>
                <TransactionAmount>{slot_payment_amount_choice_temp}</TransactionAmount>
                <TransactionCode>2002</TransactionCode>
                <TransactionNarration>DPA ONLINE TRANSACTION _ NBC</TransactionNarration>
                <TransactionDateTime>{slot_current_datetime}</TransactionDateTime>
                <LOSProductID>{slot_LOSProductID}</LOSProductID>
                <BankCode>1</BankCode>
                <NBCKey>1129%10786%2002</NBCKey>
                <SegmentType>{slot_segment_type}</SegmentType>
                <SchemeType>{slot_scheme_type}</SchemeType>
                <TenorValue>{slot_tenor_code}</TenorValue>
                <CurrencyCode>AED</CurrencyCode>
                <TotalAssetValue>{slot_payment_amount_choice_temp}</TotalAssetValue>
                <InsuranceAmount>0</InsuranceAmount>
                <MaintenanceCost>0</MaintenanceCost>
                <DownPaymentAmount>0</DownPaymentAmount>
                <FinanceStartDate>{slot_current_date}</FinanceStartDate>
                <FirstInstallmentStartDate>20220827</FirstInstallmentStartDate>
                <ProfitRate>{slot_profit_rate}</ProfitRate>
                <ServiceTaxAmount>0</ServiceTaxAmount>
                <GraceFlag>Y</GraceFlag>
                <SupplierGracePeriod>{slot_SupplierGracePeriod}</SupplierGracePeriod>
                <SupplierGraceFrequency>D</SupplierGraceFrequency>
                <CustomerGracePeriod>{slot_CustomerGracePeriod}</CustomerGracePeriod>
                <CustomerGraceFrequency>D</CustomerGraceFrequency>
                <GraceRate>{slot_profit_rate}</GraceRate>
                <BalloonPaymentAmount>0</BalloonPaymentAmount>
                <ReComputeIRR>Y</ReComputeIRR>
                <ProfitStartDate>{slot_current_date}</ProfitStartDate>
                <Frequency>M</Frequency>
                <ProductCategory>{slot_productcategory}</ProductCategory>
                <ChannelCode>DPA</ChannelCode>
                <ChannelBranchCode>998</ChannelBranchCode>
                <ChannelRoleID>CSO</ChannelRoleID>
                <DirectSourcingAgentEmailID>crm3@dib.ae</DirectSourcingAgentEmailID>
                <UserID>DPAUSER</UserID>
                <RequestDate>{slot_current_date}</RequestDate>
                <SukukStartSerialNumber/>
                <SukukEndSerialNumber/>
                <SukukNumber/>
                <BulkPurchaseReceiptNumber/>
                <BulkPurchaseRemainingBalance/>
                <BulkPurchaseExpiryDate/>
                <CreateContract
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation">
                    <Udf_Details>
                        <Field_Name>COMM_MEASURE_UNIT</Field_Name>
                        <Field_Value>BONDS</Field_Value>
                    </Udf_Details>
                    <Udf_Details>
                        <Field_Name>COMM_UNIT_PRICE</Field_Name>
                        <Field_Value>10</Field_Value>
                    </Udf_Details>
                    <GoodsDetails>
                        <AssetDetails>
                            <AssetSeqNo>1</AssetSeqNo>
                            <AssetStatus>Y</AssetStatus>
                            <AssetFinanceAmount>{slot_payment_amount_choice_temp}</AssetFinanceAmount>
                            <Description>NATIONAL BONDS -</Description>
                        </AssetDetails>
                        <ApplicationDetails>
                            <Vendor_Code>0000099</Vendor_Code>
                            <Downpayment>0</Downpayment>
                        </ApplicationDetails>
                        <BrandCode>99</BrandCode>
                        <Quantity>{slot_quantity}</Quantity>
                    </GoodsDetails>
                </CreateContract>
                <TransactionType>PersonalFinanceForSTLTransaction</TransactionType>
                <ChannelIdentifier>7</ChannelIdentifier>
                <JourneyVersion>PFSTL2</JourneyVersion>
                <SalaryAmount>{slot_MonthlySalary}</SalaryAmount>
                <SalaryDetails>
                    <Salary>
                        <SalaryAmount>{slot_SalaryAmount_first}</SalaryAmount>
                        <SalaryDate>{slot_SalaryDate_first}</SalaryDate>
                    </Salary>
                    <Salary>
                        <SalaryAmount>{slot_SalaryAmount_second}</SalaryAmount>
                        <SalaryDate>{slot_SalaryDate_second}</SalaryDate>
                    </Salary>
                    <Salary>
                        <SalaryAmount>{slot_SalaryAmount_third}</SalaryAmount>
                        <SalaryDate>{slot_SalaryDate_third}</SalaryDate>
                    </Salary>
                <isSalChanged>N</isSalChanged>
                <Remarks/>
                </SalaryDetails>
                <eChequeFlag>{slot_cheque_required}</eChequeFlag>
                <EmployerCode>{slot_employer_id}</EmployerCode>
                <EmployerName>{slot_employer_name}</EmployerName>
                <DateOfJoining>{slot_DateOfJoining}</DateOfJoining>
                <UAEResidentSince>{slot_UAEResidentSince}</UAEResidentSince>
                <AdditionalIncome>N</AdditionalIncome>
            </PostTransferReqDetails>
        </MessageRequestBody>
    </PFPostTransferConfirmationRequest>"""
    
    #xml=xml_preprocess(review_service)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_confirm_service_request=str(DigitalSignatureClient3(referral_service,privkey))
    # print("_------------------------>",slot_get_offer_request)
    
    
