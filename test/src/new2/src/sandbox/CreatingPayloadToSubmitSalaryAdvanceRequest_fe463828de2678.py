def run():
    global slot_submit_advance_request
    global slot_user_acc_num
    global slot_user_cif
    global slot_user_acc_num
    global slot_advance_required
    global slot_max_advance
    global slot_user_acc_num
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    user_branch = slot_user_acc_num[:3]
    submit_advance_request_txt = f"""<UpdateAccountRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/UpdateAccount"
    xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
      <MessageHeader xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ServiceId>0339</ServiceId>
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
        <ServiceCode>DPASYSTEM</ServiceCode>
        <XRef>{xref}</XRef>
        <BranchId>{user_branch}</BranchId>
        <CustomerIdentifier>{slot_user_cif}</CustomerIdentifier>
        <AccountId>{slot_user_acc_num}</AccountId>
        <TayseerAmount>{slot_advance_required}</TayseerAmount>
        <EligibleAmount>{slot_max_advance}</EligibleAmount>
        <ChangedDebitAccountIdentifier>
        {slot_user_acc_num}</ChangedDebitAccountIdentifier>
      </MessageRequestBody>
    </UpdateAccountRequest>"""
    #print(f"Submit Salary request without signature ========> {submit_advance_request_txt}")
    xml=xml_preprocess(submit_advance_request_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_submit_advance_request=str(DigitalSignatureClient3(xml,privkey))
    #print("Submit Salary Advance Payload_------------------------>",slot_submit_advance_request)
