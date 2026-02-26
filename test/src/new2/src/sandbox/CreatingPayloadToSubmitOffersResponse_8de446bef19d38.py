def run():
    global slot_rmn
    global slot_submit_offers_choice_request
    global slot_user_offers_dict
    global slot_user_selected_offer
    global slot_offer_acceptance
    global slot_user_final_offer
    global slot_pac_RequestID
    global slot_pac_ServiceId
    global slot_pac_TransactionType
    global slot_nbo_RequestID
    global slot_nbo_ServiceId
    global slot_nbo_TransactionType
    global slot_user_cif
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    user_offer_details = slot_user_offers_dict[slot_user_selected_offer]
    
    EventID_Dict = {
        "later": "100032",
        "no": "100033",
        "now": "100034"
    }
    
    ExternalRefernceNumber = ""
    EventID = EventID_Dict[slot_offer_acceptance] # based on now, no, later
    ServiceID = ""
    ProductType = ""
    ProductCode = ""
    FieldID = slot_rmn
    FieldValue = "whatsapp"
    Remarks = "DPA"
    Channel = "DPA"
    BranchCode = ""
    TransactionType = ""
    TransactionStatus = "S"
    RField1 = ""
    RField2 = "EN"
    RField4 = "DPA OFFER"
    RemindMeLaterInDays = "0"
    RequestDate = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    
    if slot_user_final_offer == "PAC":
        ExternalRefernceNumber = slot_pac_RequestID
        ServiceID = slot_pac_ServiceId
        ProductType = user_offer_details["OfferDescription"]
        ProductCode = "PREAPPROVED"
        TransactionType = slot_pac_TransactionType
    else:
        ExternalRefernceNumber = slot_nbo_RequestID
        ServiceID = slot_nbo_ServiceId
        ProductType = user_offer_details["SubProduct01"]
        ProductCode = "NBO"
        RField1 = "CAMPAIGNCODE"
        TransactionType = slot_nbo_TransactionType
    
    submit_offers_choice_text = f"""<tran:TransactionAuditRequest
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
        xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
        xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
        xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
        xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
        xmlns:tran="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Transaction/TransactionAudit"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
        xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
        xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
        xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
        xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment">
        <tran:MessageRequestHeader>
            <mes:ServiceId>1425</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:Language>Canonical</mes:Language>
            <mes:DigitalSignature/>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
        </tran:MessageRequestHeader>
        <tran:MessageRequestBody>
            <tran:ReqDetails>
                <cus:CustomerRecord>
                    <cus2:CustomerInformation>
                        <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                        <cus2:CustomerSegment></cus2:CustomerSegment>
                    </cus2:CustomerInformation>
                </cus:CustomerRecord>
                <tran:ExternalRefernceNumber>{ExternalRefernceNumber}</tran:ExternalRefernceNumber>
                <tran:EventID>{EventID}</tran:EventID>
                <tran:ServiceID>{ServiceID}</tran:ServiceID>
                <tran:ProductType>{ProductType}</tran:ProductType>
                <tran:ProductCode>{ProductCode}</tran:ProductCode>
                <tran:RequestDate>{RequestDate}</tran:RequestDate>
                <tran:Fields>
                    <tran:FieldID>{FieldID}</tran:FieldID>
                    <tran:FieldValue>{FieldValue}</tran:FieldValue>
                </tran:Fields>
                <tran:Remarks>{Remarks}</tran:Remarks>
                <tran:Channel>{Channel}</tran:Channel>
                <tran:BranchCode>{BranchCode}</tran:BranchCode>
                <tran:TransactionType>{TransactionType}</tran:TransactionType>
                <tran:TransactionStatus>{TransactionStatus}</tran:TransactionStatus>
                <tran:RField1>{RField1}</tran:RField1>
                <tran:RField2>{RField2}</tran:RField2>
                <tran:RField4>{RField4}</tran:RField4>
                <tran:RemindMeLaterInDays>{RemindMeLaterInDays}</tran:RemindMeLaterInDays>
            </tran:ReqDetails>
        </tran:MessageRequestBody>
    </tran:TransactionAuditRequest>
    """
    
    
    
    xml=xml_preprocess(submit_offers_choice_text)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_submit_offers_choice_request=str(DigitalSignatureClient3(xml,privkey))
    # print("slot_submit_offers_choice_request------------------------>",slot_submit_offers_choice_request)
