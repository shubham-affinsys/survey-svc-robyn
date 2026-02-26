def run():
    global slot_service_9203_request
    global slot_9203_pp_TxnType
    global slot_9203_pp_Version
    global slot_9203_pp_DeliveryStatus
    global slot_9203_pp_MerchantId
    global slot_9203_pp_Password
    global slot_9203_pp_TxnRefNo
    global slot_9203_pp_TxnDateTime
    global slot_9203_pp_SecureHash
    global slot_9203_ServiceCode
    global slot_9203_XRef
    global slot_uaepgs_TxnFlowStatus
    global slot_payment_processed
    global slot_payment_reference_id
    global slot_uaepgs_AuthCode
    global slot_9203_UpBranch
    global slot_9203_ApplicationId
    global slot_9203_FeeAmount
    global slot_9203_DepAcctIdFrom_AccountId
    global slot_9203_DepAcctIdFrom_AccountCurrency
    global slot_9203_DepAcctIdFrom_BranchId
    global slot_9203_DepAcctIdTo_AccountId
    global slot_9203_DepAcctIdTo_AccountCurrency
    global slot_9203_DepAcctIdTo_BranchId
    global slot_9203_CurrencyAmount_Amount
    global slot_9203_CurrencyAmount_CurrencyRate
    global slot_uaepgs_Amount
    global slot_uaepgs_TxnDateTime
    global slot_9203_ACCTXNMIS_RELREF
    global slot_9203_ACCTXNMIS_RELATEDACC
    global slot_9203_BaseEnvironment_OriginatorName
    global slot_9203_BaseEnvironment_BankId
    global slot_9203_BaseEnvironment_NetworkRefId
    global slot_9203_RefId
    global slot_9203_Category
    global slot_9203_DueDate
    global slot_9203_InitialDate
    global slot_9203_ValueDate
    global slot_9203_TransactionCode
    global slot_9203_InStringCode
    global slot_9203_TransactionDesc
    global slot_9203_AdditionalText
    from datetime import datetime
    
    time_stamp = datetime.today().strftime("%Y%m%d")
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    
    txt = f"""
    <p:PerformPaymentGatewayConfirmationRequest xmlns:p="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Digital/PerformPaymentGatewayConfirmation" xmlns:p1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:p10="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/Fee" xmlns:p11="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:p12="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails" xmlns:p2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:p3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/TransferInformation" xmlns:p4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:p5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:p6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:p7="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CustomCommonComponents/V1/CustomCommonElementTypes" xmlns:p8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation" xmlns:p9="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ForeignExchangeRateInformation" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:schemaLocation="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Digital/PerformPaymentGatewayConfirmation.xsd ">
      <p:MessageRequestHeader>
        <p1:ServiceId>9203</p1:ServiceId>
        <p1:ServiceRequestorId>DPA</p1:ServiceRequestorId>
        <p1:ServiceProviderId>CORE</p1:ServiceProviderId>
        <p1:RequestID>{req_id}</p1:RequestID>
        <p1:Language>Canonical1</p1:Language>
        <p1:TimeStamp>{time_stamp}</p1:TimeStamp>
        <p1:RequestLifeCycleStage>RQST</p1:RequestLifeCycleStage>
        <p1:MessageStatus>Y</p1:MessageStatus>
        <DigitalSignature/>
      </p:MessageRequestHeader>
      <p:MessageRequestBody>
        <p:PerformPaymentGatewayConfirmationDetails>
          <p:pp_TxnType>{slot_9203_pp_TxnType}</p:pp_TxnType>
          <p:pp_Version>{slot_9203_pp_Version}</p:pp_Version>
          <p:pp_DeliveryStatus>{slot_9203_pp_DeliveryStatus}</p:pp_DeliveryStatus>
          <p:pp_MerchantId>{slot_9203_pp_MerchantId}</p:pp_MerchantId>
          <p:pp_Password>{slot_9203_pp_Password}</p:pp_Password>
          <p:pp_TxnRefNo>{slot_9203_pp_TxnRefNo}</p:pp_TxnRefNo>
          <p:pp_TxnDateTime>{slot_9203_pp_TxnDateTime}</p:pp_TxnDateTime>
          <p:pp_SecureHash>{slot_9203_pp_SecureHash}</p:pp_SecureHash>
          <p:ServiceCode>{slot_9203_ServiceCode}</p:ServiceCode>
          <p:XRef>{slot_9203_XRef}</p:XRef>
          <p:TxnFlowStatus>{slot_uaepgs_TxnFlowStatus}</p:TxnFlowStatus>
          <p:pp_ResponseCode>{slot_payment_processed}</p:pp_ResponseCode>
          <p:pp_ResponseMessage/>
          <p:pp_RetreivalReferenceNo>{slot_payment_reference_id}</p:pp_RetreivalReferenceNo>
          <p:pp_AuthCode>{slot_uaepgs_AuthCode}</p:pp_AuthCode>
          <p:UpBranch>{slot_9203_UpBranch}</p:UpBranch>
          <p:ApplicationId>{slot_9203_ApplicationId}</p:ApplicationId>
          <p:FeeAmount>{slot_9203_FeeAmount}</p:FeeAmount>
          <p3:TransferInformation>
            <p3:DepAcctIdFrom>
              <p4:AccountId>{slot_9203_DepAcctIdFrom_AccountId}</p4:AccountId>
              <p4:AccountCurrency>{slot_9203_DepAcctIdFrom_AccountCurrency}</p4:AccountCurrency>
              <p8:BankInformation>
                 <p8:BranchId>{slot_9203_DepAcctIdFrom_BranchId}</p8:BranchId>
              </p8:BankInformation>
            </p3:DepAcctIdFrom>
            <p3:DepAcctIdTo>
               <p4:AccountId>{slot_9203_DepAcctIdTo_AccountId}</p4:AccountId>
              <p4:AccountCurrency>{slot_9203_DepAcctIdTo_AccountCurrency}</p4:AccountCurrency>
              <p8:BankInformation>
                 <p8:BranchId>{slot_9203_DepAcctIdTo_BranchId}</p8:BranchId>
              </p8:BankInformation>
            </p3:DepAcctIdTo>
            <p3:CurrencyAmount>
              <p4:Amount>{slot_9203_CurrencyAmount_Amount}</p4:Amount>
              <p4:CurrencyRate>{slot_9203_CurrencyAmount_CurrencyRate}</p4:CurrencyRate>
              <p4:CurrencyCode>AED</p4:CurrencyCode>
            </p3:CurrencyAmount>
            <p9:ForeignExchangeRateInformation>
               <p9:CurrencyAmount>
                  <p4:Amount>{slot_uaepgs_Amount}</p4:Amount>
                  <p4:CurrencyCode>AED</p4:CurrencyCode>
               </p9:CurrencyAmount>
               <p9:ExpDate>{slot_uaepgs_TxnDateTime}</p9:ExpDate>
            </p9:ForeignExchangeRateInformation>
            <p3:ACCTXNMIS>
              <p3:RELREF>{slot_9203_ACCTXNMIS_RELREF}</p3:RELREF>
              <p3:RELATEDACC>{slot_9203_ACCTXNMIS_RELATEDACC}</p3:RELATEDACC>
            </p3:ACCTXNMIS>
            <p11:BaseEnvironment>
              <p11:NetworkTxInfo>
                  <p11:OriginatorName>{slot_9203_BaseEnvironment_OriginatorName}</p11:OriginatorName>
                  <BankId>{slot_9203_BaseEnvironment_BankId}</BankId>
                  <NetworkRefId>{slot_9203_BaseEnvironment_NetworkRefId}</NetworkRefId>
               </p11:NetworkTxInfo>
            </p11:BaseEnvironment>
            <p3:RefId>{slot_9203_RefId}</p3:RefId>
            <p3:AuthorizationStatus>A</p3:AuthorizationStatus>
            <p3:Category>{slot_9203_Category}</p3:Category>
            <p3:DueDate>{slot_9203_DueDate}</p3:DueDate>
            <p3:InitialDate>{slot_9203_InitialDate}</p3:InitialDate>
            <p3:ValueDate>{slot_9203_ValueDate}</p3:ValueDate>
            <p3:TransactionCode>{slot_9203_TransactionCode}</p3:TransactionCode>
            <p3:InStringCode>{slot_9203_InStringCode}</p3:InStringCode>
            <p3:TransactionDesc>{slot_9203_TransactionDesc}</p3:TransactionDesc>
            <p3:AdditionalText>{slot_9203_AdditionalText}</p3:AdditionalText>
          </p3:TransferInformation>
        </p:PerformPaymentGatewayConfirmationDetails>
      </p:MessageRequestBody>
    </p:PerformPaymentGatewayConfirmationRequest>"""
    
    xml = xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_9203_request = str(DigitalSignatureClient3(xml, privkey))
    
