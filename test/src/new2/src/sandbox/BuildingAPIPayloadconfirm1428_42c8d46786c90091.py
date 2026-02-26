def run():
    global slot_current_date
    global slot_current_datetime
    global slot_temp_branc
    global slot_temp_branch_code
    global slot_confirm_service_request
    global slot_iban_num
    global slot_confirm_service_request
    global slot_user_cif
    global slot_CustomerSegment
    global slot_OldApplicationID
    global slot_FinnOneAPSID
    global slot_txn_ref_num
    global slot_CustomerType
    global slot_user_cif
    global slot_temp_branch_code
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
    global slot_payment_amount_choice_temp
    global slot_current_date
    global slot_FirstInstallmentStartDate
    global slot_profitrate
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_profitrate
    global slot_current_date
    global slot_current_date
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_BulkPurchaseReceiptNumber
    global slot_BulkPurchaseRemainingBalance
    global slot_BulkPurchaseExpiryDate
    global slot_payment_amount_choice_temp
    global slot_SukukNumber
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
    confirm_service = f"""<PFPostTransferConfirmationRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1428</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <PostTransferReqDetails>
             <CustomerRecord xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
                <CustomerInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
                   <CustomerId>{slot_user_cif}</CustomerId>
                   <PersonInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation">
                      <NameAddressType>Billing</NameAddressType>
                   </PersonInformation>
                   <CustomerSegment>{slot_CustomerSegment}</CustomerSegment>
                </CustomerInformation>
             </CustomerRecord>
             <ServiceCode>DPASYSTEM</ServiceCode>
             <ExternalRefernceNumber>{req_id}</ExternalRefernceNumber>
             <OldApplicationID>{slot_OldApplicationID}</OldApplicationID>
             <BankReferenceNumber>{slot_FinnOneAPSID}</BankReferenceNumber>
             <NBCTransactionReferenceNumber>{slot_txn_ref_num}</NBCTransactionReferenceNumber>
             <CustomerType>{slot_CustomerType}</CustomerType>
             <CustomerNumber>{slot_user_cif}</CustomerNumber>
             <CustomerBranch>{slot_temp_branch_code}</CustomerBranch>
             <CustomerName>{slot_FullName}</CustomerName>
             <CustomerAddress>{slot_address}</CustomerAddress>
             <CustomerMobile>{slot_rmn_contry_code}</CustomerMobile>
             <CustomerEmail>{slot_email}</CustomerEmail>
             <CustomerLanguage>ENG</CustomerLanguage>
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
             <FirstInstallmentStartDate>{slot_FirstInstallmentStartDate}</FirstInstallmentStartDate>
             <ProfitRate>{slot_profitrate}</ProfitRate>
             <ServiceTaxAmount>0</ServiceTaxAmount>
             <GraceFlag>Y</GraceFlag>
             <SupplierGracePeriod>{slot_SupplierGracePeriod}</SupplierGracePeriod>
             <SupplierGraceFrequency>D</SupplierGraceFrequency>
             <CustomerGracePeriod>{slot_CustomerGracePeriod}</CustomerGracePeriod>
             <CustomerGraceFrequency>D</CustomerGraceFrequency>
             <GraceRate>{slot_profitrate}</GraceRate>
             <BalloonPaymentAmount>0</BalloonPaymentAmount>
             <ReComputeIRR>Y</ReComputeIRR>
             <ProfitStartDate>{slot_current_date}</ProfitStartDate>
             <Frequency>M</Frequency>
             <ProductCategory>PERSONAL</ProductCategory>
             <ChannelCode>DPA</ChannelCode>
             <ChannelBranchCode>998</ChannelBranchCode>
             <ChannelRoleID>CSO</ChannelRoleID>
             <DirectSourcingAgentEmailID>crm3@dib.ae</DirectSourcingAgentEmailID>
             <UserID>DPAUSER</UserID>
             <RequestDate>{slot_current_date}</RequestDate>
             <SukukStartSerialNumber>{slot_SukukStartSerialNumber}</SukukStartSerialNumber>
             <SukukEndSerialNumber>{slot_SukukEndSerialNumber}</SukukEndSerialNumber>
             <SukukNumber>{slot_SukukNumber}</SukukNumber>
             <BulkPurchaseReceiptNumber>{slot_BulkPurchaseReceiptNumber}</BulkPurchaseReceiptNumber>
             <BulkPurchaseRemainingBalance>{slot_BulkPurchaseRemainingBalance}</BulkPurchaseRemainingBalance>
             <BulkPurchaseExpiryDate>{slot_BulkPurchaseExpiryDate}</BulkPurchaseExpiryDate>
             <CreateContract xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation">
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
                   <Quantity>{slot_SukukNumber}</Quantity>
                </GoodsDetails>
             </CreateContract>
             <TransactionType>PersonalFinanceOfferForTopUpTransaction</TransactionType>"""+reqstr2+"""
          </PostTransferReqDetails>
       </MessageRequestBody>
    </PFPostTransferConfirmationRequest>
    """
    
    #xml=xml_preprocess(confirm_service)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_confirm_service_request=str(DigitalSignatureClient3(confirm_service,privkey))
    print("_------------------------>",slot_confirm_service_request)
