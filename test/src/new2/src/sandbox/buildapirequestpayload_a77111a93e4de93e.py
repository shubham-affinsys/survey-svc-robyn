def run():
    global slot_get_customer_info_request_0300
    global slot_mobile_number
    global channel_id
    global slot_get_customer_info_request_0300
    global slot_user_cif
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    #print("user cif",slot_user_cif)
    #slot_user_cif = "8611246"
    txt=f"""
    <GetCustomerInformationRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0300</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">CORE</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <QueryCustomers>
             <QueryCustomer>
                <CustomerId>{slot_user_cif}</CustomerId>
                <ServiceCode>DPSSYSTEM</ServiceCode>
                <XRef>{req_id}</XRef>
             </QueryCustomer>
          </QueryCustomers>
       </MessageRequestBody>
    </GetCustomerInformationRequest>"""
    
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_customer_info_request_0300=str(DigitalSignatureClient3(xml,privkey))
    print("_------------------------>",slot_get_customer_info_request_0300)
    
    slot_mobile_number = channel_id
