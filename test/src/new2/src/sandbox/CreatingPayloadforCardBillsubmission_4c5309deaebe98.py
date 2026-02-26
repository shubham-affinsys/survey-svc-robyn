def run():
    global slot_submit_card_payment_request
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_cif
    global slot_payment_amount_choice
    global slot_acc_num
    # print("in code node creating payload...")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    card_base64 = slot_user_card_dict[slot_user_card_choice]["base64"]
    # print("card_base64 ===> ", card_base64)
    # print("slot_acc_num ===> ", slot_acc_num)
    # print("slot_user_cif ====> ", slot_user_cif)
    # print("slot_payment_amount_choice ===> ", slot_payment_amount_choice)
    
    submit_card_payment = f"""<ns7:UpdateRequest xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
      <ns7:MessageRequestHeader xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns4:ServiceId xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        0331</ns4:ServiceId>
        <ns4:ServiceRequestorId xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        DPA</ns4:ServiceRequestorId>
        <ns4:ServiceProviderId xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        CCM</ns4:ServiceProviderId>
        <ns4:RequestID xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        {req_id}</ns4:RequestID>
        <ns4:TimeStamp xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        {time_stamp}</ns4:TimeStamp>
        <ns4:RequestLifeCycleStage xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        RQST</ns4:RequestLifeCycleStage>
        <ns4:MessageStatus xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        Y</ns4:MessageStatus>
        <ns4:Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</ns4:Language>
        <DigitalSignature/>
      </ns7:MessageRequestHeader>
      <ns7:MessageRequestBody>
        <ns7:RequestDetails>
          <ns7:SourceCode>DPASYSTEM</ns7:SourceCode>
          <ns6:CardData xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData">
            <ns6:CIFNumber>{slot_user_cif}</ns6:CIFNumber>
            <ns6:CardInformation>
              <ns6:CardNumber>{card_base64}</ns6:CardNumber>
            </ns6:CardInformation>
            <ns6:DebitCreditDetails>
              <ns6:PaymentAmount>{slot_payment_amount_choice}</ns6:PaymentAmount>
              <ns6:PrimaryAccountNum>{slot_acc_num}</ns6:PrimaryAccountNum>
            </ns6:DebitCreditDetails>
          </ns6:CardData>
        </ns7:RequestDetails>
      </ns7:MessageRequestBody>
    </ns7:UpdateRequest>"""
    # print("after setting slots in request str....")
    
    
    xml=xml_preprocess(submit_card_payment)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_submit_card_payment_request=str(DigitalSignatureClient3(xml,privkey))
    # print("slot_submit_card_payment_request------------------------>",slot_submit_card_payment_request)
