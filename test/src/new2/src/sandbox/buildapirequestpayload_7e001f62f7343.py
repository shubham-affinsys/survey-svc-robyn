def run():
    global slot_get_customer_info_request
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    txt=f"""
    <ns52:GetCustomerInformationRequest xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerInformation">
      <ns52:MessageRequestHeader xmlns:ns54="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
        <ns54:ServiceId>0342</ns54:ServiceId>
        <ns54:ServiceRequestorId>DPA</ns54:ServiceRequestorId>
        <ns54:ServiceProviderId>IBM</ns54:ServiceProviderId>
        <ns54:RequestID>{req_id}</ns54:RequestID>
        <ns54:TimeStamp>20120723</ns54:TimeStamp>
        <ns54:RequestLifeCycleStage>RQST</ns54:RequestLifeCycleStage>
        <ns54:MessageStatus>Y</ns54:MessageStatus>
        <ns54:Language>Canonical</ns54:Language>
        <DigitalSignature/>
      </ns52:MessageRequestHeader>
      <ns52:MessageRequestBody>
        <ns52:QueryCustomers>
          <ns52:QueryCustomer>
            <ns52:ServiceCode>DPASYSTEM</ns52:ServiceCode>
            <ns52:XRef>{req_id}</ns52:XRef>
            <ns52:MobileNumber>{slot_rmn}</ns52:MobileNumber>
          </ns52:QueryCustomer>
        </ns52:QueryCustomers>
      </ns52:MessageRequestBody>
    </ns52:GetCustomerInformationRequest>
    """
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_get_customer_info_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_customer_info_request)
