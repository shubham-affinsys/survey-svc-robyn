def run():
    global slot_rmn
    global channel_id
    global slot_otp_message
    global slot_otp_req_id
    global slot_time_stamp
    global slot_generate_otp_request
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_otp_req_id
    global slot_time_stamp
    global slot_otp_req_id
    global slot_rmn
    global slot_otp_message
    global slot_otp_message
    global slot_rmn
    global slot_otp_message
    slot_rmn = channel_id
    slot_otp_message = "is your OTP to initiate Auto Finance application with DIB"
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    slot_otp_req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    slot_time_stamp = datetime.today().strftime('%Y%m%d')
    txt=f"""<onet:GenerateOneTimePasswordRequest 	xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:onet="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/OneTimePasswordAuthentication" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
    <mes:MessageHeader>
    <mes:ServiceId>2677</mes:ServiceId>
    <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
    <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
    <mes:RequestID>{slot_otp_req_id}</mes:RequestID>
    <mes:Language>Canonical</mes:Language>
    <mes:TimeStamp>{slot_time_stamp}</mes:TimeStamp>
    <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
    <mes:MessageStatus>Y</mes:MessageStatus>
    <DigitalSignature/>
    </mes:MessageHeader>
    <onet:MessageRequestBody>
    <onet:OTPReqDetails>
    <onet:TransactionReferenceNumber>{slot_otp_req_id}</onet:TransactionReferenceNumber>
    <onet:ChannelIdentifier>DPA</onet:ChannelIdentifier>
    <onet:CustomerNumber></onet:CustomerNumber>
    <onet:EmailID></onet:EmailID>
    <onet:MobileNumber>{slot_rmn}</onet:MobileNumber>
    <onet:Language>ENG</onet:Language>
    <onet:Operation>SEND</onet:Operation>
    <onet:MessagePart1></onet:MessagePart1>
    <onet:MessagePart2>{slot_otp_message}</onet:MessagePart2>
    <onet:RField1/>
    </onet:OTPReqDetails>
    </onet:MessageRequestBody>
    </onet:GenerateOneTimePasswordRequest>
    """
    xml=xml_preprocess(txt)
    xml = xml.replace(slot_otp_message.replace(" ","")," "+slot_otp_message)
    xml = xml.replace("OTPis","OTP is")
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_generate_otp_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_generate_otp_request)
