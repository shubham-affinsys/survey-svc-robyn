def run():
    global slot_payroll_service_request
    global slot_user_cif
    global slot_NationId
    global slot_PassportNumber
    global slot_country
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import uuid
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #slot_NationId = "784199345687323"
    #slot_user_cif = "8611246"
    #slot_rmn = "919304047517"
    #slot_PassportNumber = "8611246"
    #slot_country = "AE"
    
    payroll_service = f"""<get:GetCustomerPayrollStatusRequest xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:get="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerPayrollStatus" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
       <get:MessageRequestHeader>
          <mes:ServiceId>7105</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:Language>Canonical</mes:Language>
          <DigitalSignature/>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
       </get:MessageRequestHeader>
       <get:MessageRequestBody>
          <get:GetCustomerPayrollStatus>
             <get:QueryCustomer>
                <get:CustomerId>{slot_user_cif}</get:CustomerId>
                <get:ServiceCode>DPASYSTEM</get:ServiceCode>
                <get:XRef>{req_id}</get:XRef>
                <get:EmiratesId>{slot_NationId}</get:EmiratesId>
                <get:PassportNumber>{slot_PassportNumber}</get:PassportNumber>
                <get:Nationality>{slot_country}</get:Nationality>
                <get:CustomerSegment/>
             </get:QueryCustomer>
          </get:GetCustomerPayrollStatus>
       </get:MessageRequestBody>
    </get:GetCustomerPayrollStatusRequest>
    """
    
    xml=xml_preprocess(payroll_service)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_payroll_service_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_offer_request)
