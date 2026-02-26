def run():
    global slot_user_credit_limit
    global slot_7104_request
    global slot_7104_request
    global slot_7104_request
    global slot_7104_request
    global slot_user_cif
    global slot_segment_type
    global slot_scheme_type
    global slot_productcategory
    global slot_OutStandingLimit
    global slot_user_credit_limit
    global slot_FinnOneAPSID
    global slot_NationId
    global slot_7104_request
    global slot_user_credit_limit
    # print("Debug msg",slot_debug)
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #slot_user_cif = "8611246"
    slot_user_credit_limit = str(slot_user_credit_limit).replace(',', '').replace(' ','')
    
    slot_7104_request = f"""<cred:CreditLimitIncDecRequest xmlns:cred="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Card/V1/CreditLimitIncDec" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
       <cred:MessageRequestHeader>
          <mes:ServiceId>7104</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>FINNONE</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:Language>Canonical</mes:Language>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:RequestLifeCycleStage>RQUST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
          <DigitalSignature/>
       </cred:MessageRequestHeader>
      <cred:MessageRequestBody>
         <cred:RequestDetails>
             <cred:referenceNumber>{req_id}</cred:referenceNumber>
             <cred:cifNo>{slot_user_cif}</cred:cifNo>
             <cred:customerSegment>{slot_segment_type}</cred:customerSegment>
             <cred:schemeId>{slot_scheme_type}</cred:schemeId>
             <cred:productCategory>{slot_productcategory}</cred:productCategory>
             <cred:existingCardLimit>{slot_OutStandingLimit}</cred:existingCardLimit>
             <cred:desiredCardLimit>{slot_user_credit_limit}</cred:desiredCardLimit>
             <cred:newFinnOneAppId>{slot_FinnOneAPSID}</cred:newFinnOneAppId>
             <cred:limitIncDecFlag>D</cred:limitIncDecFlag>
             <cred:emiratesId>{slot_NationId}</cred:emiratesId>
          </cred:RequestDetails>
       </cred:MessageRequestBody>
    </cred:CreditLimitIncDecRequest>"""
    
    slot_7104_request=xml_preprocess(slot_7104_request)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_7104_request=str(DigitalSignatureClient3(slot_7104_request,privkey))
    # print("_------------------------>",slot_get_offer_request)
