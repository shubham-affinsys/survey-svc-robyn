def run():
    global slot_nbo_offer_request
    global slot_user_cif
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    nbo_offer_txt = f"""
    <pref:PreFetchDetailsRequest xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation" xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" xmlns:pref="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService" xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
       <pref:MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">9551</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </pref:MessageRequestHeader>
       <pref:MessageRequestBody>
          <pref:ReqDetails>
             <CustomerRecord xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
                <CustomerInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
                   <CustomerId>{slot_user_cif}</CustomerId>
                   <CustomerSegment>MUMAYYAZ</CustomerSegment>
                </CustomerInformation>
             </CustomerRecord>
             <pref:ServiceCode>MBSSYSTEM</pref:ServiceCode>
             <pref:OfferType>ALL</pref:OfferType>
          </pref:ReqDetails>
       </pref:MessageRequestBody>
    </pref:PreFetchDetailsRequest>
    """
    xml=xml_preprocess(nbo_offer_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_nbo_offer_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
