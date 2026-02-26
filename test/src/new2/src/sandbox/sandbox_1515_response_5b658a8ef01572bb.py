def run():
    global slot_bypass_cc_contract_confirmation
    global slot_abort
    global slot_msg
    global slot_contract_confirmation_response
    global slot_abort
    global slot_1515_CardReferenceNumber
    global slot_1515_CardNumberGenerated
    global slot_1515_ApplicationID
    global slot_1515_EmbossedName
    global slot_1515_CardProductCode
    global slot_1515_CardLimit
    global slot_1515_CardLimit_picsum
    global slot_1515_CardLimit_picsum
    global slot_1515_CardLimit_picsum
    global slot_1515_CardLimit_picsum
    global slot_1515_EKMobileNumber
    global slot_1515_EKEmailID
    global slot_1515_CardNumberGenerated
    global slot_1515_CardNumberGenerated
    global slot_1515_card_type
    global slot_logo
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_contract_confirmation_response
    global slot_1515_CardLimit_picsum
    global slot_1515_CardLimit_picsum
    global slot_1515_CardNumberGenerated
    global slot_final_image
    global channel_id
    global slot_1515_CardLimit_picsum
    global slot_1515_CardNumberGenerated
    global slot_productcode
    global slot_1515_CardNumberGenerated
    global slot_statuscode
    global slot_1515_CardLimit
    if slot_bypass_cc_contract_confirmation:
        slot_contract_confirmation_response = """
            <CompositeInstantCardIssueResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
           <MessageResponseHeader>
              <ns3:ServiceId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1515</ns3:ServiceId>
              <ns3:ServiceRequestorId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns3:ServiceRequestorId>
              <ns3:ServiceProviderId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns3:ServiceProviderId>
              <ns3:RequestID xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000100055756</ns3:RequestID>
              <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
              <ns3:TimeStamp xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230602</ns3:TimeStamp>
              <ns3:RequestLifeCycleStage xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns3:RequestLifeCycleStage>
              <ns3:MessageStatus xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns3:MessageStatus>
           </MessageResponseHeader>
           <MessageResponseBody>
              <ReturnCodeDetails>
                 <StatusCode>0</StatusCode>
                 <StatusDesc>SUCCESS</StatusDesc>
              </ReturnCodeDetails>
              <ResponseDetails>
                 <CardReferenceNumber>MBA0000100055756</CardReferenceNumber>
                 <CardNumberGenerated>426105******3169</CardNumberGenerated>
                 <ApplicationID>7814372</ApplicationID>
                 <EmbossedName>CHAIMA HANNACHI</EmbossedName>
                 <CardProductCode>SCP</CardProductCode>
                 <CardLimit>5000</CardLimit>
                 <EKMobileNumber>0553213214</EKMobileNumber>
                 <EKEmailID>pravin.jeno-uat@dibuat.ae</EKEmailID>
                 <ReferenceName1/>
                 <ReferencePhone1/>
                 <ReferenceName2/>
                 <ReferencePhone2/>
                 <DebitPaymentOption>M</DebitPaymentOption>
              </ResponseDetails>
              <cus:CustomerRecord xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation" xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation" xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" xmlns:com1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication" xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:com="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance" xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                 <cus1:CustomerIdentification>
                    <cus1:CustomerLoginName>dibuat5101</cus1:CustomerLoginName>
                    <cus1:CustomerLoginId>462075</cus1:CustomerLoginId>
                    <cus1:CustomerRole>2</cus1:CustomerRole>
                 </cus1:CustomerIdentification>
                 <cus2:CustomerInformation>
                    <cus2:CustomerId>0002255</cus2:CustomerId>
                    <per:PersonInformation>
                       <per:PersonName>
                          <per:LastName>HANNACHI</per:LastName>
                          <per:FirstName>CHAIMA</per:FirstName>
                       </per:PersonName>
                       <per:Languages>
                          <per:PrimaryLanguage>ENG</per:PrimaryLanguage>
                       </per:Languages>
                    </per:PersonInformation>
                    <cus2:CustomerSegment>RETAIL</cus2:CustomerSegment>
                    <cus2:CustomerType>I</cus2:CustomerType>
                 </cus2:CustomerInformation>
              </cus:CustomerRecord>
              <GetCardDetails>
                 <ResponseDetails>
                    <SourceCode>MBSSYSTEM</SourceCode>
                    <Xref/>
                    <CardInfo/>
                    <ReturnValue>0</ReturnValue>
                    <ErrorCode/>
                    <ErrorMessage/>
                    <ns3:CardData xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve" xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve" xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/RetrieveCardInfo">
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction/>
                          <ns3:CardInformation>
                             <ns3:CardNumber>TkRVM09ESTJNREV6TkRZeU1qSTFNUT09</ns3:CardNumber>
                             <ns3:CardType>D</ns3:CardType>
                             <ns3:CardCategory>Debit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>072023</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate>092020</ns3:CardPreviousExpiryDate>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>009520000225501</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit/>
                          <ns3:AvailableCreditLimit/>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit/>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance/>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement/>
                          <ns3:TotalCreditLimit/>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>ELEC CHIP PLAT NONE PVT BANKING</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount/>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>Y</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction/>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDU3ODI2MDEyMjU4NDI1Nw==</ns3:CardNumber>
                             <ns3:CardType>D</ns3:CardType>
                             <ns3:CardCategory>Debit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>072023</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate>092020</ns3:CardPreviousExpiryDate>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>009580000225501</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit/>
                          <ns3:AvailableCreditLimit/>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit/>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance/>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement/>
                          <ns3:TotalCreditLimit/>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>ELEC CHIP PLAT NONE PVT BANKING</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount/>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>Y</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>60619.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDc5MDY2Nw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200030002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-31619.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-31619.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>60619.75</ns3:Billingaccount>
                          <ns3:CashLimit>26100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-02-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>60619.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>60619.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-03-06</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>29000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>60619.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDY1Mzc1OA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>REDDY</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200040002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-31619.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-31619.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>60619.75</ns3:Billingaccount>
                          <ns3:CashLimit>26100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>60619.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>60619.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>29000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>17958.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDU2ODIyMA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>REDDY</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200050002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-9958.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-9958.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>17958.25</ns3:Billingaccount>
                          <ns3:CashLimit>7200</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>17958.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>17958.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>8000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>22021.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDI2MjQ0NA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>REDDY</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200060002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-12021.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-12021.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>22021.25</ns3:Billingaccount>
                          <ns3:CashLimit>9000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>22021.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>22021.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>14098.4</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDU0NjU0MTAwMDY3NjkyMA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>REDDY</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200070002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-7998.4</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-7998.4</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>14098.4</ns3:Billingaccount>
                          <ns3:CashLimit>5490</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>14098.4</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>14098.4</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>6100</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>DED-COBRAND VISA REWARDS</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>80934.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDg5MzMwNQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>SANDEEP</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200080002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-41934.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-41934.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>80934.75</ns3:Billingaccount>
                          <ns3:CashLimit>35100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>80934.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>80934.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>39000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>22021.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDc4MjMzNA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>SANDEEP</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200090002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-12021.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-12021.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>22021.25</ns3:Billingaccount>
                          <ns3:CashLimit>9000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>22021.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>22021.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>19989.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDY1NTc0Ng==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>PRADEEP</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200100002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-10989.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-10989.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>19989.75</ns3:Billingaccount>
                          <ns3:CashLimit>8100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>19989.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>19989.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>9000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>50665.4</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDg5NTcwNg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>PRADEEP</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200110002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-26565.4</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-26565.4</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>50665.4</ns3:Billingaccount>
                          <ns3:CashLimit>21690</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>50665.4</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>50665.4</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>24100</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>17958.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDk0OTA0MA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>FULLNAME 0002255</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200120002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-9958.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-9958.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>17958.25</ns3:Billingaccount>
                          <ns3:CashLimit>7200</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>17958.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>17958.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>8000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>26084.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDE5NDE1OQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>FULLNAME 0002255</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>062027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200130002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-14084.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-14084.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>26084.25</ns3:Billingaccount>
                          <ns3:CashLimit>10800</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>26084.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>26084.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>12000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>22021.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDk1MTc4MA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>FULLNAME 0002255</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200140002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-12021.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-12021.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>22021.25</ns3:Billingaccount>
                          <ns3:CashLimit>9000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>22021.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>22021.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>17958.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDIwMjY0OA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>SANDEEP KUTTIKOTTAYIL</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200150002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-9958.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-9958.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>17958.25</ns3:Billingaccount>
                          <ns3:CashLimit>7200</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>17958.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>17958.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>8000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>19989.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDk0OTM2Mg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>SHEMIN ANTOAN</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200160002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-10989.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-10989.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>19989.75</ns3:Billingaccount>
                          <ns3:CashLimit>8100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>19989.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>19989.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>9000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>6483.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDYyNDYzMDE5MDIzNzg0NA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>HASITHA NASSAR</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200170002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-2483.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-2483.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>6483.25</ns3:Billingaccount>
                          <ns3:CashLimit>3600</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-08</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>6483.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>6483.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-02</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>4000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>EMIRATES SKYWARD-PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>4370.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDYyNDYzMDE5MDg5NTkxNA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>HASITHA NASSAR</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200180002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-1370.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-1370.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>4370.25</ns3:Billingaccount>
                          <ns3:CashLimit>2700</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-08</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>4370.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>4370.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-02</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>3000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>EMIRATES SKYWARD-PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>22021.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDgxMDU3Mg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>HASITHA NASSAR NASSAR</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200190002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-12021.25</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-12021.25</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>22021.25</ns3:Billingaccount>
                          <ns3:CashLimit>9000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>22021.25</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>22021.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>40304.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDAyMDY0NA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>HASITHA NASSAR NASSAR</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200200002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-21304.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-21304.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>40304.75</ns3:Billingaccount>
                          <ns3:CashLimit>17100</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>40304.75</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>40304.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>19000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDExNzQyNA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>HASITHA NASSAR NASSAR</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>122027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200210002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5400</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>6000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>5400</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>6000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>5181.25</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDU0NjU0MTAwMDMyNTg5MA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>012028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200220002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>9818.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>9818.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>4000</ns3:Billingaccount>
                          <ns3:CashLimit>13500</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>578.33</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>5181.25</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>15000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>DED-COBRAND VISA REWARDS</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>2487.47</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDkyNTQ1Mw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200230002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>450000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>497512.53</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>217.7</ns3:Billingaccount>
                          <ns3:CashLimit>450000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>217.7</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>2487.47</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>500000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>Y</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDYyNDYzMDE5MDY1MjI4MQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200240002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>6300</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>6300</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-08</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-02</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>EMIRATES SKYWARD-PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDYyNDYzMDE5MDA4ODUzNg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200250002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>8000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>10000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>8000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-08</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-02</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>EMIRATES SKYWARD-PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDMzNTYzOA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200260002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>10400</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>13000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>10400</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>13000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDYyNDYzMDE5MDg2NjExMw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200270002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>5600</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-08</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-02</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>EMIRATES SKYWARD-PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDE0MzI3MQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200280002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>6400</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>8000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>6400</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>8000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDYxODM2Mw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200290002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>5600</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDQxMTIxNQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200300002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>16000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>20000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>16000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>20000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDUwNDgyOQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200310002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>7200</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>9000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>7200</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>9000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDExNzY5Nw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>022028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200320002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>9600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>12000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>9600</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>12000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDI1NTgyOA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>112027</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>Active</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200330002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>0</ns3:Billingaccount>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-03-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-04-03</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDU0MjQxNQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200340002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>5600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>41733.75</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDYwMTc3Mw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>CHANDRA REDDY</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200350002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-1733.75</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-1733.75</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>40788.75</ns3:Billingaccount>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-04-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>3342.87</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>41733.75</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-05-04</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDAwNTk4Mw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200360002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDcxMDUyNQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200370002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>28800</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>36000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>28800</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>36000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDg2NDM0OA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>PRADEEP RATHINAM</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200380002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>16000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>20000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>16000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>20000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDM0NDQ4MQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>PRADEEP RATHINAM</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200390002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDY0MjkzNA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200400002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>16000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>20000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>16000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>20000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDg5NjYwNQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200410002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>12000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>15000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>12000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>15000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>16045</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDkyMzg1NA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200420002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>-1045</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>-1045</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount>15100</ns3:Billingaccount>
                          <ns3:CashLimit>12000</ns3:CashLimit>
                          <ns3:LastStatementDate>2023-04-09</ns3:LastStatementDate>
                          <ns3:MinimumAmountDue>1057.8</ns3:MinimumAmountDue>
                          <ns3:OutstandingBalance>16045</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate>2023-05-04</ns3:PaymentDueDate>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>15000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDA3MjcwMg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200430002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDU4MDQ3Mg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>CHANDRA MOULI</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200440002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>32000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDIwNjcyMg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>PRADEEP RATHINAM</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200450002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>13600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>17000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>13600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>17000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDI2NDQ1Nw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>FULLNAME 0002255</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200460002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>4000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>5000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>4000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>5000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDU0NjU0MTAwMDgyMzI4Mg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>FULLNAME 0002255</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200470002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>32560</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>40700</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>32560</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>40700</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>DED-COBRAND VISA REWARDS</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDQ0MjM0Mw==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200480002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>11200</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>14000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>11200</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>14000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTAzMTAwMDQxNzEwNg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200490002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>8000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>10000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>8000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - CLASSIC</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA0NDAwMTU5MzEwNg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200500002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>5600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - GOLD</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTAzMTAwMDI4ODc1NA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200510002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>11200</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>14000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>11200</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>14000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - CLASSIC</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA0NDAwMTUxNTM0OQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>032028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200520002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>8000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>10000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>8000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>N</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - GOLD</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>P3</ns3:StatusReason>
                          <ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDczMTY0Ng==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200530002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>5600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>7000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>5600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>7000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>Y</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDA2MDc3Mg==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200540002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>9600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>12000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>9600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>12000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>Y</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDEwMDYyOA==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200550002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>9600</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>12000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>9600</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>12000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>Y</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDczOTAyOQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200560002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>12800</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>16000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>12800</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>16000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>Y</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                       <ns3:DebitCreditDetails>
                          <ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
                          <ns3:CardInformation>
                             <ns3:CardNumber>NDI2MTA1NTAwMDM1MzE2OQ==</ns3:CardNumber>
                             <ns3:CardType>C</ns3:CardType>
                             <ns3:CardCategory>Credit Card</ns3:CardCategory>
                             <ns3:EmbrossedName>CHAIMA HANNACHI</ns3:EmbrossedName>
                             <ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
                             <ns3:CardExpiryDate>082028</ns3:CardExpiryDate>
                             <ns3:CardPreviousExpiryDate/>
                             <ns3:ActivationStatus>InActive</ns3:ActivationStatus>
                             <ns3:ShadowAccountNumber>4200570002255000</ns3:ShadowAccountNumber>
                             <ns3:PrimaryCardNumber/>
                             <ns3:Supplimentary>1</ns3:Supplimentary>
                          </ns3:CardInformation>
                          <ns3:AvailableCashLimit>4000</ns3:AvailableCashLimit>
                          <ns3:AvailableCreditLimit>5000</ns3:AvailableCreditLimit>
                          <ns3:Billingaccount/>
                          <ns3:CashLimit>4000</ns3:CashLimit>
                          <ns3:LastStatementDate/>
                          <ns3:MinimumAmountDue/>
                          <ns3:OutstandingBalance>0</ns3:OutstandingBalance>
                          <ns3:PaymentDueDate/>
                          <ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
                          <ns3:TotalCreditLimit>5000</ns3:TotalCreditLimit>
                          <ns3:Redemmable>Y</ns3:Redemmable>
                          <ns3:ProductType>PRIME CARD - PLATINUM</ns3:ProductType>
                          <ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
                          <ns3:ForcePINChange>1</ns3:ForcePINChange>
                          <ns3:StatusReason>NM</ns3:StatusReason>
                          <ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
                          <ns3:AllowedSetPIN>Y</ns3:AllowedSetPIN>
                          <ns3:PINGenerated>N</ns3:PINGenerated>
                          <ns3:Reserved1>Y</ns3:Reserved1>
                          <ns3:TokenStatus/>
                       </ns3:DebitCreditDetails>
                    </ns3:CardData>
                    <MemoLastBlock/>
                    <Stoplistflag/>
                    <Stoplistreasoncode/>
                    <StopListStartDate/>
                    <StopListEndDate/>
                    <NotPostedPayment/>
                    <CardLevel/>
                    <BasicCardNumber/>
                    <BasicCardNumberActivation/>
                    <BasicCardNumberStatus/>
                    <StatementOutput/>
                 </ResponseDetails>
              </GetCardDetails>
           </MessageResponseBody>
        </CompositeInstantCardIssueResponse>
        """
    
    """
       <ReturnCodeDetails>
             <StatusCode>0</StatusCode>
             <StatusDesc>SUCCESS</StatusDesc>
          </ReturnCodeDetails>
          <ResponseDetails>
             <CardReferenceNumber>MBA0000100055756</CardReferenceNumber>
             <CardNumberGenerated>426105******3169</CardNumberGenerated>
             <ApplicationID>7814372</ApplicationID>
             <EmbossedName>CHAIMA HANNACHI</EmbossedName>
             <CardProductCode>SCP</CardProductCode>
             <CardLimit>5000</CardLimit>
             <EKMobileNumber>0553213214</EKMobileNumber>
             <EKEmailID>pravin.jeno-uat@dibuat.ae</EKEmailID>
             <ReferenceName1/>
             <ReferencePhone1/>
             <ReferenceName2/>
             <ReferencePhone2/>
             <DebitPaymentOption>M</DebitPaymentOption>
          </ResponseDetails>
    """
    
    
    CREDIT_CARDS_DESCRIPTION = {
        "DER": {
            "name": "Consumer Reward",
        },
    
        "DEP": {
            "name": "Consumer Platinum",
        },
    
        "EKP": {
            "name": "Emirates Skywards Platinum"
        },
    
        "EKI": {
            "name": "Emirates Skywards Infinite"
        },
    
        "EKS": {
            "name": "Emirates Skywards Signature"
        },
        "SHI":{
            "name":"Shams Infinite"
        },
        "SHP":{
                
                "name": "Shams Platinum"
            },
        "SHS":{
                "name":"Shams Signature"
         }
    }
    
    PRODUCT_CODE_IMAGE_MAPPING = {
        "DEP":"CP","DER":"CR","EKI":"EKI","EKP":"EKP","EKS":"EKS"
    }
    
    import json
    import base64
    
    response_contract_confirm= replace_nulls(xml_to_dict(slot_contract_confirmation_response))
    slot_abort = "yes"
    slot_msg = ""
    
    if get_value_of(response_contract_confirm,"ReturnCodeDetails").get("StatusCode") == "0":
       slot_abort = "no"
       ResponseDetails = get_value_of(response_contract_confirm,"MessageResponseBody")["ResponseDetails"]
       
       slot_1515_CardReferenceNumber = ResponseDetails.get("CardReferenceNumber")
       slot_1515_CardNumberGenerated = ResponseDetails.get("CardNumberGenerated")
       slot_1515_ApplicationID = ResponseDetails.get("ApplicationID")
       slot_1515_EmbossedName = ResponseDetails.get("EmbossedName")
       slot_1515_CardProductCode = ResponseDetails.get("CardProductCode")
       
       slot_1515_CardLimit = ResponseDetails.get("CardLimit")
       slot_1515_CardLimit_picsum = str(slot_1515_CardLimit).replace(",","").replace(" ","")
       slot_1515_CardLimit_picsum = float(slot_1515_CardLimit_picsum)
       slot_1515_CardLimit_picsum = customize_amount(slot_1515_CardLimit_picsum)[:-3]
       slot_1515_CardLimit_picsum = "AED " + slot_1515_CardLimit_picsum
       
       slot_1515_EKMobileNumber = ResponseDetails.get("EKMobileNumber")
       slot_1515_EKEmailID = ResponseDetails.get("EKEmailID")
       slot_1515_CardNumberGenerated = str(slot_1515_CardNumberGenerated)
       slot_1515_CardNumberGenerated = slot_1515_CardNumberGenerated[:6] + "*" * 6 + slot_1515_CardNumberGenerated[-4:]
       slot_1515_card_type = CREDIT_CARDS_DESCRIPTION[slot_productcode]["name"]
       slot_logo =  MINIO_URL_INTERNAL + "/files/picsum_assets/"+ slot_final_image
       
    
        
    else:
       slot_abort = "yes"
       slot_msg = "Unable to process your request. Please try after some time."
       slot_statuscode = get_value_of(response_contract_confirm,"ReturnCodeDetails").get("StatusCode")
       slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"CC Confirm API Invalid Response StatusCode - {slot_statuscode}")
    
