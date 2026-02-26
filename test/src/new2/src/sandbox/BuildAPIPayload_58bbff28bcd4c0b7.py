def run():
    global slot_ipo_details_request
    global slot_ipo_details_request
    import uuid
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    #request_id = str(uuid.uuid1())
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    txt=f"""<lis:IPOServiceRequest xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:lis="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/IPO/ListOfIPOServices">
       <MessageRequestHeader>
          <mes:ServiceId>3087</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>IPO</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:Language>Canonical</mes:Language>
          <mes:RequestLifeCycleStage>REST</mes:RequestLifeCycleStage>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <IPOCode></IPOCode>
       </MessageRequestBody>
    </lis:IPOServiceRequest>"""
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_ipo_details_request=str(DigitalSignatureClient3(xml,privkey))
    print("_------------------------>",slot_ipo_details_request)
