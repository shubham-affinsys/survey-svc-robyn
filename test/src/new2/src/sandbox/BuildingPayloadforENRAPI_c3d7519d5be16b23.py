def run():
    global slot_reference_number
    global slot_submit_enr_request
    global slot_epp_data
    global slot_selected_epp
    global slot_user_cif
    global slot_ShadowAccountNumber
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    from datetime import datetime
    
    slot_reference_number = req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime("%Y%m%d")
    
    transaction = slot_epp_data[slot_selected_epp]
    
    pac_offers = f"""
    <EarlySettlementBookingRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/EarlySettlementBooking" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
       <MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6319</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <MicrofilmReferenceNumber>{transaction["ReferenceNumber"]}</MicrofilmReferenceNumber>
          <MicrofilmSequenceNumber>{transaction["SequenceNumber"]}</MicrofilmSequenceNumber>
          <CustomerNumber>{slot_user_cif}</CustomerNumber>
          <ShadowAccountNumber>{slot_ShadowAccountNumber}</ShadowAccountNumber>
          <Channel>DPA</Channel>
       </MessageRequestBody>
    </EarlySettlementBookingRequest>
    """
    
    xml = xml_preprocess(pac_offers)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    
    slot_submit_enr_request = str(DigitalSignatureClient3(xml, privkey))
    # print("_------------------------>",slot_get_offer_request)
    
