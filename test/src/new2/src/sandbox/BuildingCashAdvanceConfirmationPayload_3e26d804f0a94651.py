def run():
    global slot_cash_adv_confirm_request
    global slot_user_cif
    global slot_last_name
    global slot_first_name
    global slot_card_num
    global slot_payment_amount_choice
    global slot_acc_num
    global slot_tenor_code
    global slot_monthly_charges
    global slot_monthly_installment_amt
    global slot_user_cif
    global slot_rmn
    global slot_encrypted_otp
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    cash_adv_confirm_txt = f"""
    <cre:CashAdvanceServiceConfirmationRequest
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:car="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:cre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CreateCashAdvanceService"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:pay="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/PaymentInformation"
        xmlns:fun="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/FundXferInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:ben="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/BeneficiaryInformation"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:fee="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/Fee"
        xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:rem="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/RemittanceInformation"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:pay1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Payment/PayerInformation"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
        <cre:MessageRequestHeader>
            <mes:ServiceId>2644</mes:ServiceId>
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
                <car:CardData>
                    <car:ExternalHostRefNo/>
                    <car:DebitCreditDetails>
                        <car:CardInformation>
                            <car:CardNumber>{slot_card_num}</car:CardNumber>
                            <car:CardType>C</car:CardType>
                        </car:CardInformation>
                        <car:PaymentAmount>{slot_payment_amount_choice}</car:PaymentAmount>
                        <car:PrimaryAccountNum>{slot_acc_num}</car:PrimaryAccountNum>
                        <car:BankName/>
                        <car:TenorTransType>CC2</car:TenorTransType>
                        <car:Tenor>{slot_tenor_code}</car:Tenor>
                        <car:FeeAmount/>
                        <car:MonthlyRecurringFee>{slot_monthly_charges}</car:MonthlyRecurringFee>
                        <car:MonthlyInstallAmt>{slot_monthly_installment_amt}</car:MonthlyInstallAmt>
                        <car:Reserved1/>
                        <car:Reserved2/>
                        <car:Reserved3/>
                    </car:DebitCreditDetails>
                </car:CardData>
                <twof:TwoFactorAuthentication>
                    <twof:SecurityQuestion>
                        <twof:QuestionIdentifier/>
                    </twof:SecurityQuestion>
                    <twof:SecurityAnswer>
                        <twof:AnswerHash/>
                    </twof:SecurityAnswer>
                </twof:TwoFactorAuthentication>
                <cre:OTPReqDetails>
                    <cre:CustomerNumber>{slot_user_cif}</cre:CustomerNumber>
                    <cre:Language>ENG</cre:Language>
                    <cre:MobileNumber>{slot_rmn}</cre:MobileNumber>
                    <cre:OTPValue>{slot_encrypted_otp}</cre:OTPValue>
                </cre:OTPReqDetails>
                <cre:SourceCode>DPASYSTEM</cre:SourceCode>
                <cre:ValueDate>{time_stamp}</cre:ValueDate>
                <cre:SMSNotification>true</cre:SMSNotification>
                <cre:TransactionType>CreditCardCashAdvance</cre:TransactionType>
                <cre:TransactionCurrency>AED</cre:TransactionCurrency>
                <cre:ChannelIdentifier>7</cre:ChannelIdentifier>
                <cre:OTPValidationRequired>Y</cre:OTPValidationRequired>
                <cre:SecurityQuestionRequired>N</cre:SecurityQuestionRequired>
            </cre:ReqDetails>
        </cre:MessageRequestBody>
    </cre:CashAdvanceServiceConfirmationRequest>
    """
    xml=xml_preprocess(cash_adv_confirm_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_cash_adv_confirm_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
