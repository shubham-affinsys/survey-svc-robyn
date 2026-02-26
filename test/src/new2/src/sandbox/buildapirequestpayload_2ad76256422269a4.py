def run():
    global slot_end_date
    global slot_start_date
    global slot_get_card_stmt_request
    global slot_start_date
    global slot_end_date
    global slot_card_num
    from datetime import datetime, timedelta,date
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_end_date = date.today().strftime("%d/%m/%Y")
    x = datetime.today() + timedelta(days=-30)
    slot_start_date = x.strftime("%d/%m/%Y")
    #print("Debug msg",slot_debug)
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    txt=f"""
    <RetrieveRequest
      xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve"
      xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
      <MessageRequestHeader>
        <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0704</ServiceId>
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
        <RequestDetails>
          <SourceCode>DPASYSTEM</SourceCode>
          <StartDate>{slot_start_date}</StartDate>
          <EndDate>{slot_end_date}</EndDate>
          <CardData xmlns="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData">
            <CardInformation>
              <CardNumber>{slot_card_num}</CardNumber>
            </CardInformation>
            <TransactionDetails>
              <Transaction>
                <Transactiontype>U</Transactiontype>
              </Transaction>
            </TransactionDetails>
          </CardData>
        </RequestDetails>
      </MessageRequestBody>
    </RetrieveRequest>
    """
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_card_stmt_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_card_stmt_request)
