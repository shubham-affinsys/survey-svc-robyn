def run():
    global slot_get_offer_request
    global slot_user_cif
    # print("Debug msg",slot_debug)
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    
    pac_offers = f"""<PreFetchDetailsRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService">
    
             <MessageRequestHeader>
    
                <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1438</ServiceId>
    
                <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
    
                <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ServiceProviderId>
    
                <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
    
                <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
    
                <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
    
                <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
    
                <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
    
                <DigitalSignature/>
    
             </MessageRequestHeader>
    
             <MessageRequestBody>
    
                <ReqDetails>
    
                   <CustomerRecord xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord">
    
                      <CustomerInformation xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
    
                         <CustomerId>{slot_user_cif}</CustomerId>
    
                         <CustomerSegment/>
    
                      </CustomerInformation>
    
                   </CustomerRecord>
    
                   <ServiceCode>DPASYSTEM</ServiceCode>
    
                   <OfferType>CARDS</OfferType>
    
                </ReqDetails>
    
             </MessageRequestBody>
    
          </PreFetchDetailsRequest>"""
    
    xml=xml_preprocess(pac_offers)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_offer_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_offer_request)
