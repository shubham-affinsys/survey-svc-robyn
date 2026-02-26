def run():
    global slot_epp_confrim_service_request
    global slot_epp_confrim_service_request
    global slot_user_cif
    global slot_last_name
    global slot_first_name
    global slot_txn_ref_num
    global slot_tenor_code
    global slot_merchant_name
    global slot_instalment_amt
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    epp_confirm_service_txt = f"""
    <per:PerformEPPConfirmationRequest
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:per1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication"
        xmlns:per="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/PerformEPPConfirmService"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
        <per:MessageRequestHeader>
            <mes:ServiceId>2621</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <mes:Language>Canonical</mes:Language>
            <DigitalSignature/>
        </per:MessageRequestHeader>
        <per:MessageRequestBody>
            <per:ReqDetails>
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
                    </cus2:CustomerInformation>
                </cus:CustomerRecord>
                <twof:TwoFactorAuthentication>
                    <twof:SecurityQuestion>
                        <twof:QuestionIdentifier/>
                    </twof:SecurityQuestion>
                    <twof:SecurityAnswer>
                        <twof:AnswerHash/>
                    </twof:SecurityAnswer>
                </twof:TwoFactorAuthentication>
                <per:OTPReqDetails>
                    <per:MobileNumber></per:MobileNumber>
                    <per:OTPValue></per:OTPValue>
                </per:OTPReqDetails>
                <per:EPPRecord>
                    <per:ReferenceNumber>{slot_txn_ref_num}</per:ReferenceNumber>
                    <per:Tenure>{slot_tenor_code}</per:Tenure>
                    <per:Channel>DPA</per:Channel>
                    <per:BookingDateTime/>
                    <per:AgentName>{slot_merchant_name}</per:AgentName>
                    <per:Fee>{slot_instalment_amt}</per:Fee>
                </per:EPPRecord>
                <per:SMSNotification>true</per:SMSNotification>
                <per:TransactionType>EqualPaymentPlan</per:TransactionType>
                <per:ChannelIdentifier>7</per:ChannelIdentifier>
                <per:OTPValidationRequired>N</per:OTPValidationRequired>
                <per:SecurityQuestionRequired>N</per:SecurityQuestionRequired>
            </per:ReqDetails>
        </per:MessageRequestBody>
    </per:PerformEPPConfirmationRequest>
    """
    xml=xml_preprocess(epp_confirm_service_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_epp_confrim_service_request=str(DigitalSignatureClient3(xml,privkey))
    print("slot_epp_confrim_service_request =====>",slot_epp_confrim_service_request)
