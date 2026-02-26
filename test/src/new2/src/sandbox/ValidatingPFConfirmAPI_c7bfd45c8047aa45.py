def run():
    global slot_bypass_1435
    global slot_abort
    global slot_msg
    global slot_contract_confirmation_response
    global slot_contract_confirmation_response
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    if slot_bypass_1435:
        slot_contract_confirmation_response = """
        <PFPostTransferConfirmationResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation"
       xmlns:wsa="http://www.w3.org/2005/08/addressing"
       xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransferConfirmation"
       xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
       <MessageResponseHeader>
          <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1444</ns1:ServiceId>
          <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns1:ServiceRequestorId>
          <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns1:ServiceProviderId>
          <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">65C8680BBE6647EA</ns1:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220704</ns1:TimeStamp>
          <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
          <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/sp/CreateLOSApplication"
          xmlns:ns9="http://xmlns.oracle.com/pcbpel/adapter/db/NationalBondsApplication/PFPostTransferConfirmationServiceComposite/CreateLOSApplication">
          <StatusCode>GTW00000000</StatusCode>
          <StatusDescription>Success</StatusDescription>
          <PostTransferResDetails>
             <OldApplicationID/>
             <NBCTransactionReferenceNumber>400000918082</NBCTransactionReferenceNumber>
             <BankReferenceNumber>7160198</BankReferenceNumber>
             <SukukStartSerialNumber>SUK/KUE789743</SukukStartSerialNumber>
             <SukukEndSerialNumber>SUK/KUE792742</SukukEndSerialNumber>
             <SukukNumber>3000</SukukNumber>
             <SukukCertificate></SukukCertificate>
             <TransactionDateTime>7/4/2022 4:52:56 PM</TransactionDateTime>
             <BulkPurchaseReceiptNumber>000017010</BulkPurchaseReceiptNumber>
             <BulkPurchaseRemainingBalance/>
             <BulkPurchaseExpiryDate/>
             <FeeAmount>1050</FeeAmount>
             <FeePostingReference>009FEE3221851101</FeePostingReference>
          </PostTransferResDetails>
          <GetFinanceAccountDetails>
             <ns5:FinanceAccountInformation xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
                <ns5:LoanDetailsContractSummary>
                   <ns5:FlexcubeContractRefNo>009MO66221850201</ns5:FlexcubeContractRefNo>
                   <ns5:AssetValue/>
                   <ns5:Amount>30000</ns5:Amount>
                </ns5:LoanDetailsContractSummary>
             </ns5:FinanceAccountInformation>
          </GetFinanceAccountDetails>
       </MessageResponseBody>
    </PFPostTransferConfirmationResponse>
        """
    
    
    
    import json
    import base64
    response_confirm_ser=xml_to_dict(slot_contract_confirmation_response)
    slot_abort = "yes"
    slot_msg = ""
    if get_value_of(response_confirm_ser,"MessageResponseBody").get("StatusCode") == "GTW00000000":
        slot_abort = "no"
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF STL Confirm API Invalid Response")
    
