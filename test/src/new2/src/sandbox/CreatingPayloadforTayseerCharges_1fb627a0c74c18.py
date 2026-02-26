def run():
    global slot_get_tayseer_request
    global slot_user_acc_num
    global slot_max_advance
    global slot_advance_required
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    get_tayseer_details_txt = f"""<TayseerChargesInfoRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Account/TayseerChargesInfo" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageHeader xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
          <ServiceId>2607</ServiceId>
          <ServiceRequestorId>DPA</ServiceRequestorId>
          <ServiceProviderId>IBM</ServiceProviderId>
          <RequestID>{req_id}</RequestID>
          <Language>Canonical</Language>
          <TimeStamp>{time_stamp}</TimeStamp>
          <RequestLifeCycleStage>RQST</RequestLifeCycleStage>
          <MessageStatus>Y</MessageStatus>
          <DigitalSignature/>
       </MessageHeader>
       <MessageRequestBody>
          <AccountNumber>{slot_user_acc_num}</AccountNumber>
          <EligibleAmount>{slot_max_advance}</EligibleAmount>
          <Amount>{slot_advance_required}</Amount>
       </MessageRequestBody>
    </TayseerChargesInfoRequest>"""
    xml=xml_preprocess(get_tayseer_details_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_tayseer_request=str(DigitalSignatureClient3(xml,privkey))
    #print("Payload for tayseer charges_------------------------>",slot_get_tayseer_request)
