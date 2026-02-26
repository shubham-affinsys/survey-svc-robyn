def run():
    global slot_get_loan_details_request
    global slot_loan_number
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    get_loan_details_txt = f"""<ns52:GetAccountDetailsRequest xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails">
      <ns53:MessageHeader xmlns:ns53="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns53:ServiceId>0314</ns53:ServiceId>
        <ns53:ServiceRequestorId>DPA</ns53:ServiceRequestorId>
        <ns53:ServiceProviderId>IBM</ns53:ServiceProviderId>
        <ns53:RequestID>{req_id}</ns53:RequestID>
        <ns53:TimeStamp>{time_stamp}</ns53:TimeStamp>
        <ns53:RequestLifeCycleStage>RQST</ns53:RequestLifeCycleStage>
      <ns53:Language>Canonical</ns53:Language>
      <DigitalSignature/>
        <ns53:MessageStatus>Y</ns53:MessageStatus>
      </ns53:MessageHeader>
      <ns52:MessageRequestBody>
        <ns52:QueryAccountDetails>
          <ns52:QueryAccountDetail>
            <ns52:ServiceCode>DPASYSTEM</ns52:ServiceCode>
            <ns52:XRef>{xref}</ns52:XRef>
            <ns52:FlexcubeContractRefNo>
            {slot_loan_number}</ns52:FlexcubeContractRefNo>
          </ns52:QueryAccountDetail>
        </ns52:QueryAccountDetails>
      </ns52:MessageRequestBody>
    </ns52:GetAccountDetailsRequest>"""
    xml=xml_preprocess(get_loan_details_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_loan_details_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_loan_details_request)
