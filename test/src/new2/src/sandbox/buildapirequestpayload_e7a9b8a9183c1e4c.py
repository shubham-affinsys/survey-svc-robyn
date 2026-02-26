def run():
    global slot_get_account_summary_request
    global slot_branch_id
    global slot_acc_num
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    txt=f"""
    <ns57:GetAccountSummaryRequest xmlns:ns57="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountSummary">
      <ns58:MessageHeader xmlns:ns58="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns58:ServiceId>0354</ns58:ServiceId>
        <ns58:ServiceRequestorId>DPA</ns58:ServiceRequestorId>
        <ns58:ServiceProviderId>IVM</ns58:ServiceProviderId>
        <ns58:RequestID>{req_id}</ns58:RequestID>
        <ns58:TimeStamp>{time_stamp}</ns58:TimeStamp>
        <ns58:RequestLifeCycleStage>RQST</ns58:RequestLifeCycleStage>
        <ns58:MessageStatus>Y</ns58:MessageStatus>
        <ns58:Language>Canonical</ns58:Language>
        <DigitalSignature/>
      </ns58:MessageHeader>
      <ns57:MessageRequestBody>
        <ns57:NoOfTransaction>5</ns57:NoOfTransaction>
        <ns57:XRef>3434343434343</ns57:XRef>
        <ns57:SourceCode>DPASYSTEM</ns57:SourceCode>
        <ns57:BranchIdentifier>{slot_branch_id}</ns57:BranchIdentifier>
        <ns57:AccountIdentifier>{slot_acc_num}</ns57:AccountIdentifier>
      </ns57:MessageRequestBody>
    </ns57:GetAccountSummaryRequest>
    """
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_account_summary_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_summary_request)
