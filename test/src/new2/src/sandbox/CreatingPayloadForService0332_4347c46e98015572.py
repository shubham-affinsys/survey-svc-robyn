def run():
    global slot_service_0332_request
    global slot_processing_fee
    global slot_margin_money
    global slot_initial_date
    global slot_acc_num
    global slot_customer_branch
    global slot_processing_fee
    global slot_user_cif
    global slot_processing_fee
    global slot_initial_date
    global slot_initial_date
    global slot_AF_PROCESSING_FEE_TRANSACTIONCODE
    global slot_AF_PROCESSING_FEE_DESC
    global slot_AF_PROCESSING_FEE_GL
    global slot_AF_PROCESSING_FEE_BRANCH
    global slot_processing_fee
    global slot_user_cif
    global slot_processing_fee
    global slot_initial_date
    global slot_initial_date
    global slot_AF_PROCESSING_FEE_TRANSACTIONCODE
    global slot_AF_PROCESSING_FEE_DESC
    global slot_acc_num
    global slot_customer_branch
    global slot_margin_money
    global slot_user_cif
    global slot_margin_money
    global slot_initial_date
    global slot_initial_date
    global slot_AF_MARGIN_MONEY_TRANSACTIONCODE
    global slot_AF_MARGIN_MONEY_DESC
    global slot_AF_MARGIN_MONEY_GL
    global slot_AF_MARGIN_MONEY_BRANCH
    global slot_margin_money
    global slot_user_cif
    global slot_margin_money
    global slot_initial_date
    global slot_initial_date
    global slot_AF_MARGIN_MONEY_TRANSACTIONCODE
    global slot_AF_MARGIN_MONEY_DESC
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    processing_fee_leg = ""
    margin_money_leg = ""
    # setting details for Margin Money
    if float(slot_processing_fee) > 0:
        processing_fee_leg += f"""<ns61:TransferInformation>
                   <ns61:DepAcctIdTo>
                      <ns55:AccountId>{slot_acc_num}</ns55:AccountId>
                      <ns55:AccountCurrency>AED</ns55:AccountCurrency>
                      <ns54:BankInformation>
                         <ns54:BranchId>{slot_customer_branch}</ns54:BranchId>
                      </ns54:BankInformation>
                   </ns61:DepAcctIdTo>
                   <ns61:CurrencyAmount>
                      <ns55:Amount>{slot_processing_fee}</ns55:Amount>
                      <ns55:CurrencyRate>1.0000</ns55:CurrencyRate>
                   </ns61:CurrencyAmount>
                   <ns62:BaseEnvironment>
                      <ns62:NetworkTxInfo>
                         <ns62:OriginatorName>{slot_user_cif}</ns62:OriginatorName>
                      </ns62:NetworkTxInfo>
                   </ns62:BaseEnvironment>
                   <ns61:RefId>{slot_processing_fee}</ns61:RefId>
                   <ns61:Category>D</ns61:Category>
                   <ns61:InitialDate>{slot_initial_date}</ns61:InitialDate>
                   <ns61:ValueDate>{slot_initial_date}</ns61:ValueDate>
                   <ns61:TransactionCode>{slot_AF_PROCESSING_FEE_TRANSACTIONCODE}</ns61:TransactionCode>
                   <ns61:InStringCode/>
                   <ns61:AdditionalText>{slot_AF_PROCESSING_FEE_DESC}</ns61:AdditionalText>
            </ns61:TransferInformation>
            <ns61:TransferInformation>
                   <ns61:DepAcctIdTo>
                      <ns55:AccountId>{slot_AF_PROCESSING_FEE_GL}</ns55:AccountId>
                      <ns55:AccountCurrency>AED</ns55:AccountCurrency>
                      <ns54:BankInformation>
                         <ns54:BranchId>{slot_AF_PROCESSING_FEE_BRANCH}</ns54:BranchId>
                      </ns54:BankInformation>
                   </ns61:DepAcctIdTo>
                   <ns61:CurrencyAmount>
                      <ns55:Amount>{slot_processing_fee}</ns55:Amount>
                      <ns55:CurrencyRate>1.0000</ns55:CurrencyRate>
                   </ns61:CurrencyAmount>
                   <ns62:BaseEnvironment>
                      <ns62:NetworkTxInfo>
                         <ns62:OriginatorName>{slot_user_cif}</ns62:OriginatorName>
                      </ns62:NetworkTxInfo>
                   </ns62:BaseEnvironment>
                   <ns61:RefId>{slot_processing_fee}</ns61:RefId>
                   <ns61:Category>C</ns61:Category>
                   <ns61:InitialDate>{slot_initial_date}</ns61:InitialDate>
                   <ns61:ValueDate>{slot_initial_date}</ns61:ValueDate>
                   <ns61:TransactionCode>{slot_AF_PROCESSING_FEE_TRANSACTIONCODE}</ns61:TransactionCode>
                   <ns61:InStringCode/>
                   <ns61:AdditionalText>{slot_AF_PROCESSING_FEE_DESC}</ns61:AdditionalText>
                </ns61:TransferInformation>
            """
    
    
    if float(slot_margin_money) > 0:
        margin_money_leg += f"""<ns61:TransferInformation>
                   <ns61:DepAcctIdTo>
                      <ns55:AccountId>{slot_acc_num}</ns55:AccountId>
                      <ns55:AccountCurrency>AED</ns55:AccountCurrency>
                      <ns54:BankInformation>
                         <ns54:BranchId>{slot_customer_branch}</ns54:BranchId>
                      </ns54:BankInformation>
                   </ns61:DepAcctIdTo>
                   <ns61:CurrencyAmount>
                      <ns55:Amount>{slot_margin_money}</ns55:Amount>
                      <ns55:CurrencyRate>1.0000</ns55:CurrencyRate>
                   </ns61:CurrencyAmount>
                   <ns62:BaseEnvironment>
                      <ns62:NetworkTxInfo>
                         <ns62:OriginatorName>{slot_user_cif}</ns62:OriginatorName>
                      </ns62:NetworkTxInfo>
                   </ns62:BaseEnvironment>
                   <ns61:RefId>{slot_margin_money}</ns61:RefId>
                   <ns61:Category>D</ns61:Category>
                   <ns61:InitialDate>{slot_initial_date}</ns61:InitialDate>
                   <ns61:ValueDate>{slot_initial_date}</ns61:ValueDate>
                   <ns61:TransactionCode>{slot_AF_MARGIN_MONEY_TRANSACTIONCODE}</ns61:TransactionCode>
                   <ns61:InStringCode/>
                   <ns61:AdditionalText>{slot_AF_MARGIN_MONEY_DESC}</ns61:AdditionalText>
            </ns61:TransferInformation>
            <ns61:TransferInformation>
                   <ns61:DepAcctIdTo>
                      <ns55:AccountId>{slot_AF_MARGIN_MONEY_GL}</ns55:AccountId>
                      <ns55:AccountCurrency>AED</ns55:AccountCurrency>
                      <ns54:BankInformation>
                         <ns54:BranchId>{slot_AF_MARGIN_MONEY_BRANCH}</ns54:BranchId>
                      </ns54:BankInformation>
                   </ns61:DepAcctIdTo>
                   <ns61:CurrencyAmount>
                      <ns55:Amount>{slot_margin_money}</ns55:Amount>
                      <ns55:CurrencyRate>1.0000</ns55:CurrencyRate>
                   </ns61:CurrencyAmount>
                   <ns62:BaseEnvironment>
                      <ns62:NetworkTxInfo>
                         <ns62:OriginatorName>{slot_user_cif}</ns62:OriginatorName>
                      </ns62:NetworkTxInfo>
                   </ns62:BaseEnvironment>
                   <ns61:RefId>{slot_margin_money}</ns61:RefId>
                   <ns61:Category>C</ns61:Category>
                   <ns61:InitialDate>{slot_initial_date}</ns61:InitialDate>
                   <ns61:ValueDate>{slot_initial_date}</ns61:ValueDate>
                   <ns61:TransactionCode>{slot_AF_MARGIN_MONEY_TRANSACTIONCODE}</ns61:TransactionCode>
                   <ns61:InStringCode/>
                   <ns61:AdditionalText>{slot_AF_MARGIN_MONEY_DESC}</ns61:AdditionalText>
                </ns61:TransferInformation>
            """
    
    
    
    txt=f"""
    <ns51:GenerateAccEntriesRequest
      xmlns:ns51="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Account/GenerateAccEntries"
      xmlns:ns53="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountEntry"
      xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
      xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
      xmlns:ns54="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
      xmlns:ns61="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/TransferInformation"
      xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment">
      <ns52:MessageHeader>
                <ns52:ServiceId>0332</ns52:ServiceId>
                <ns52:ServiceRequestorId>DPA</ns52:ServiceRequestorId>
                <ns52:ServiceProviderId>IBM</ns52:ServiceProviderId>
                <ns52:RequestID>{req_id}</ns52:RequestID>
                <ns52:TimeStamp>{slot_initial_date}</ns52:TimeStamp>
                <ns52:RequestLifeCycleStage>RQST</ns52:RequestLifeCycleStage>
                <ns52:MessageStatus>Y</ns52:MessageStatus>
            <ns53:Language>Canonical1</ns53:Language>
            <DigitalSignature/>
             </ns52:MessageHeader>
             <ns51:MessageRequestBody>
                <ns51:ServiceCode>DPASYSTEM</ns51:ServiceCode>
                <ns51:XRef>{req_id}</ns51:XRef>
                <ns51:UpBranch>000</ns51:UpBranch>
                """
    
    txt += processing_fee_leg
    txt += margin_money_leg
    
    txt +="""   <ns51:BatchNumber/>
                <ns51:BalanceCode>Y</ns51:BalanceCode>
                <ns51:UDFUploadCode/>
                <ns51:OffSetGL/>
                <ns51:OffSetCode/>
                <ns51:AuthCode>A</ns51:AuthCode>
             </ns51:MessageRequestBody>
          </ns51:GenerateAccEntriesRequest>
    """
    
    # xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_0332_request=str(DigitalSignatureClient3(txt,privkey))
    # print("_------------------------>",slot_service_0332_request)
