def run():
    global otp_input
    global slot_validate_otp_request
    global slot_req_id
    global slot_req_id
    global slot_user_cif
    global slot_rmn
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    txt=f"""<onet:ValidateOneTimePasswordRequest xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
    xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
    xmlns:onet="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/OneTimePasswordAuthentication"
    xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
      <mes:MessageHeader>
        <mes:ServiceId>2541</mes:ServiceId>
        <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
        <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
        <mes:RequestID>{slot_req_id}</mes:RequestID>
        <mes:Language>Canonical</mes:Language>
        <mes:TimeStamp>20170117</mes:TimeStamp>
        <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
        <mes:MessageStatus>Y</mes:MessageStatus>
        <DigitalSignature/>
      </mes:MessageHeader>
      <onet:MessageRequestBody>
        <onet:OTPReqDetails>
          <onet:TransactionReferenceNumber>
          {slot_req_id}</onet:TransactionReferenceNumber>
          <onet:ChannelIdentifier>DPA</onet:ChannelIdentifier>
          <onet:CustomerNumber>{slot_user_cif}</onet:CustomerNumber>
          <onet:MobileNumber>{slot_rmn}</onet:MobileNumber>
          <onet:OTPValue>encrypted_otp</onet:OTPValue>
        </onet:OTPReqDetails>
      </onet:MessageRequestBody>
    </onet:ValidateOneTimePasswordRequest>
    """
    
    xml=xml_preprocess(txt)
    import re
    entered_otp=otp_input
    from com.company.Main import return_enc_otp
    pubkey = get_from_url(DPA_PUBLIC_KEY,"key")
    encrypted_otp = str(return_enc_otp(entered_otp,pubkey))
    #print("encrypted_otp",encrypted_otp)
    xml = xml.replace('encrypted_otp', encrypted_otp)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_validate_otp_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_validate_otp_request)
