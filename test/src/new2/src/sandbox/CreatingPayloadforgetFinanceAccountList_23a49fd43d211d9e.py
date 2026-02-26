def run():
    global slot_get_finance_accounts_request
    global slot_user_cif
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    loan_accounts_txt = f"""
    <GetFinanceAccountListRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList"
    xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
      <MessageHeader xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    
        <ServiceId>0311</ServiceId>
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
        <XRef>{xref}</XRef>
        <SourceCode>DPASYSTEM</SourceCode>
        <CustomerIdentifier>{slot_user_cif}</CustomerIdentifier>
      </MessageRequestBody>
    </GetFinanceAccountListRequest>"""
    xml=xml_preprocess(loan_accounts_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_finance_accounts_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
