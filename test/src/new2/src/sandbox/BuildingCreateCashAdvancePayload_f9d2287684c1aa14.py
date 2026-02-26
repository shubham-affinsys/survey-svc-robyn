def run():
    global slot_create_cash_adv_request
    global slot_user_cif
    global slot_last_name
    global slot_first_name
    global slot_user_cif
    global slot_card_num
    global slot_payment_amount_choice
    global slot_acc_num
    global slot_card_num
    global slot_tenor_code
    global slot_payment_amount_choice
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    create_cash_adv_txt = f"""
    <cre:CashAdvanceServiceRequest
        xmlns:car="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
        xmlns:fun="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/FundXferInformation"
        xmlns:ben="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/BeneficiaryInformation"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:fee="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/Fee"
        xmlns:cre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CreateCashAdvanceService"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:rem="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/RemittanceInformation"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:pay="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/PaymentInformation"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:pay1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/PayerInformation">
        <cre:MessageRequestHeader>
            <mes:ServiceId>2643</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:Language>Canonical</mes:Language>
            <DigitalSignature/>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <mes:FraudCheckDetails>
                <mes:IPAddress></mes:IPAddress>
                <mes:DeviceId></mes:DeviceId>
                <mes:SessionId></mes:SessionId>
                <mes:LastLoginTime></mes:LastLoginTime>
            </mes:FraudCheckDetails>
        </cre:MessageRequestHeader>
        <cre:MessageRequestBody>
            <cre:ReqDetails>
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
                                <per:LastName>{slot_last_name}</per:LastName>
                                <per:FirstName>{slot_first_name}</per:FirstName>
                            </per:PersonName>
                            <per:Languages>
                                <per:PrimaryLanguage>ENG</per:PrimaryLanguage>
                            </per:Languages>
                        </per:PersonInformation>
                        <cus2:CustomerSegment>RETAIL</cus2:CustomerSegment>
                        <cus2:WhereUnknown/>
                    </cus2:CustomerInformation>
                </cus:CustomerRecord>
                <cre:SourceCode>DPASYSTEM</cre:SourceCode>
                <car:CardData>
                    <car:CIFNumber>{slot_user_cif}</car:CIFNumber>
                    <car:DebitCreditDetails>
                        <car:CardInformation>
                            <car:CardNumber>{slot_card_num}</car:CardNumber>
                            <car:CardType>C</car:CardType>
                        </car:CardInformation>
                        <car:PaymentAmount>{slot_payment_amount_choice}</car:PaymentAmount>
                        <car:PrimaryAccountNum>{slot_acc_num}</car:PrimaryAccountNum>
                    </car:DebitCreditDetails>
                </car:CardData>
                <cre:ValueDate>{time_stamp}</cre:ValueDate>
                <cre:SMSNotification>true</cre:SMSNotification>
                <cre:TransactionType>CreditCardCashAdvance</cre:TransactionType>
                <cre:TransactionCurrency>AED</cre:TransactionCurrency>
                <cre:ChannelIdentifier>7</cre:ChannelIdentifier>
                <cre:TenorFeeRequestDetails>
                    <cre:CardNumber>{slot_card_num}</cre:CardNumber>
                    <cre:TenorCode>{slot_tenor_code}</cre:TenorCode>
                    <cre:TransactionAmount>{slot_payment_amount_choice}</cre:TransactionAmount>
                    <cre:TransactionType>CC2</cre:TransactionType>
                </cre:TenorFeeRequestDetails>
            </cre:ReqDetails>
        </cre:MessageRequestBody>
    </cre:CashAdvanceServiceRequest>"""
    xml=xml_preprocess(create_cash_adv_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_create_cash_adv_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
