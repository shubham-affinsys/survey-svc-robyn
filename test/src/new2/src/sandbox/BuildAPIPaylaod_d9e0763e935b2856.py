def run():
    global slot_query_nin_request
    global slot_ipo_name
    global slot_ipo_code
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_nin_input
    global slot_ipo_req_type
    global slot_exchange_name
    global slot_ipo_category
    global slot_ipo_tranche
    global slot_user_cif
    # print("Debug msg",slot_debug)
    import uuid
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    request_id = str(uuid.uuid1())
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    txt = f"""
    <ipos:IPOServiceRequest
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:ipos="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/IPO/IPOServices"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:twof="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/TwoFactorAuthentication"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
        xmlns:crat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation">
        <ipos:MessageRequestHeader>
            <mes:ServiceId>3051</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>IPO</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:Language>Canonical</mes:Language>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <DigitalSignature/>
        </ipos:MessageRequestHeader>
        <ipos:MessageRequestBody>
            <ipos:arg0>
                <ipos:ipoCode>{slot_ipo_code}</ipos:ipoCode>
                <ipos:leadBankCode>{slot_lead_bank_code}</ipos:leadBankCode>
                <ipos:recBankCode>{slot_receiving_bank_code}</ipos:recBankCode>
                <ipos:reqUIID>{request_id}</ipos:reqUIID>
                <ipos:requestType>SRS</ipos:requestType>
            </ipos:arg0>
            <ipos:arg1>{slot_nin_input}</ipos:arg1>
            <ipos:arg2>050</ipos:arg2>
            <ipos:ServiceCode>DPSSYSTEM</ipos:ServiceCode>
            <ipos:IPOReqType>{slot_ipo_req_type}</ipos:IPOReqType>
            <ipos:ExchangeName>{slot_exchange_name}</ipos:ExchangeName>
            <ipos:IPOCategory>{slot_ipo_category}</ipos:IPOCategory>
            <ipos:IPOTranche>{slot_ipo_tranche}</ipos:IPOTranche>
            <ipos:IPOName>slot_ipo_name</ipos:IPOName>
            <cus:CustomerRecord>
                <cus2:CustomerInformation>
                    <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                </cus2:CustomerInformation>
            </cus:CustomerRecord>
        </ipos:MessageRequestBody>
    </ipos:IPOServiceRequest>
    """
    xml=xml_preprocess(txt)
    xml = xml.replace("slot_ipo_name", slot_ipo_name)
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_query_nin_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_query_nin_request)
    
