def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_get_account_balance_request
    global slot_user_cif
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    txt=f"""
    <GetAccountDetailsRequest
      xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails" xmlns:ns23="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails">
      <ns6:MessageHeader xmlns:ns6="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns6:ServiceId>0302</ns6:ServiceId>
        <ns6:ServiceRequestorId>DPA</ns6:ServiceRequestorId>
        <ns6:ServiceProviderId>CORE</ns6:ServiceProviderId>
        <ns6:RequestID>{req_id}</ns6:RequestID>
        <ns6:TimeStamp>20220218</ns6:TimeStamp>
        <ns6:RequestLifeCycleStage>RQST</ns6:RequestLifeCycleStage>
        <ns6:MessageStatus>Y</ns6:MessageStatus>
        <ns6:Language>Canonical</ns6:Language>
        <DigitalSignature/>
      </ns6:MessageHeader>
      <ns23:MessageRequestBody>
        <ns23:QueryAccountDetails>
          <ns23:QueryAccountDetail>
            <ns23:ServiceCode>DPASYSTEM</ns23:ServiceCode>
            <ns23:XRef>{req_id}</ns23:XRef>
            <ns23:CustomerIdentifier>{slot_user_cif}</ns23:CustomerIdentifier>
          </ns23:QueryAccountDetail>
        </ns23:QueryAccountDetails>
      </ns23:MessageRequestBody>
    </GetAccountDetailsRequest>"""
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_account_balance_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
