def run():
    global slot_1442_request
    global slot_1442_request
    global slot_1442_request
    global slot_1442_request
    global slot_user_cif
    global slot_CustomerType
    global slot_country
    global slot_CustomerSegment
    global slot_user_cif
    # print("Debug msg",slot_debug)
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #slot_user_cif = "8611246"
    
    
    
    
    
    slot_1442_request = f"""
    
    <pfp:PFPostTransferRequest xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:pers="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation">
        <pfp:MessageRequestHeader>
            <mes:ServiceId>1442</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>DPA1688471721482</mes:RequestID>
            <mes:TimeStamp>20230704</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:Language>Canonical1</mes:Language>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <DigitalSignature/>
    
        </pfp:MessageRequestHeader>
    
        <pfp:MessageRequestBody>
    
            <pfp:PostTransferReqDetails>
    
                <cus:CustomerRecord>
    
                    <cus2:CustomerInformation>
    
                        <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
    
                        <cus2:CustomerType>{slot_CustomerType}</cus2:CustomerType>
    
                        <pers:PersonInformation>
    
                            <pers:NameAddressType/>
    
                            <pers:NationalityCode>{slot_country}</pers:NationalityCode>
    
                        </pers:PersonInformation>
    
                        <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
    
                    </cus2:CustomerInformation>
                </cus:CustomerRecord>
                <pfp:CustomerNumber>{slot_user_cif}</pfp:CustomerNumber>
                <pfp:ProductType>CARDS</pfp:ProductType>
                <pfp:JourneyVersion/>
            </pfp:PostTransferReqDetails>
        </pfp:MessageRequestBody>
    </pfp:PFPostTransferRequest>
    """
    
    
    xml=xml_preprocess(slot_1442_request)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_1442_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_offer_request)
    print("slot_1442_request",slot_1442_request)
    
    
    
    
    
    
    
    
    
