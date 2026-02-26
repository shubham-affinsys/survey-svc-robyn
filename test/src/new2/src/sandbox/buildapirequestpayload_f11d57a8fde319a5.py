def run():
    global slot_get_card_list_request
    global slot_user_cif
    # print("Debug msg",slot_debug)
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    txt=f"""
    <ns8:RetrieveRequest xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve">
      <ns8:MessageRequestHeader xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns4:ServiceId>0701</ns4:ServiceId>
        <ns4:ServiceRequestorId>DPA</ns4:ServiceRequestorId>
        <ns4:ServiceProviderId>IVM</ns4:ServiceProviderId>
        <ns4:RequestID>{req_id}</ns4:RequestID>
        <ns4:TimeStamp>{time_stamp}</ns4:TimeStamp>
        <ns4:RequestLifeCycleStage>RQST</ns4:RequestLifeCycleStage>
        <ns4:MessageStatus>Y</ns4:MessageStatus>
        <ns4:Language>Canonical</ns4:Language>
        <DigitalSignature/>
      </ns8:MessageRequestHeader>
      <ns8:MessageRequestBody>
        <ns8:RequestDetails>
          <ns8:SourceCode>DPASYSTEM</ns8:SourceCode>
          <ns6:CardData xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData">
            <ns6:CIFNumber>{slot_user_cif}</ns6:CIFNumber>
          </ns6:CardData>
        </ns8:RequestDetails>
      </ns8:MessageRequestBody>
    </ns8:RetrieveRequest>"""
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_card_list_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_card_list_request)
