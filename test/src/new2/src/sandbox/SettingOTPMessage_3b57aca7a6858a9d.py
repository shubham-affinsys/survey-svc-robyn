def run():
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_otp_message
    global slot_email_before_otp
    global slot_email
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_req_id
    global slot_generate_otp_request
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_email
    global slot_email
    global slot_rmn
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_req_id
    global slot_req_id
    global slot_user_cif
    global slot_email
    global slot_rmn
    global slot_otp_message
    global slot_otp_message
    global slot_rmn
    global slot_otp_message
    # print("slot_otp_message ===> ", slot_otp_message)
    interactive_list_subtitle = "All Banking Services"
    slot_interactive_list_title = "Main Menu"
    
    slot_otp_message = "is your OTP for Settlement of Personal Finance service request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone."
    # print("slot_otp_message ===> ", slot_otp_message)
    
    
    
    
    
    slot_email_before_otp = slot_email
    
    
    
    
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
        
    print("==========> ", slot_rmn)
    
    slot_get_customer_info_response = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    slot_get_customer_info_response = re.sub(r"</\w*?:", "</", slot_get_customer_info_response)
    
    slot_get_customer_info_response = slot_get_customer_info_response.replace("</EMailIAddresses>","</EMailIAddresses>\n")
    slot_get_customer_info_response = slot_get_customer_info_response.replace("<EMailIAddresses>","<EMailIAddresses>\n")
    slot_get_customer_info_response = slot_get_customer_info_response.replace("</Address>","</Address>\n")
    
    email_temp = re.findall(r'</EMailAddress><EMailAddress><Address>(.*)</Address>',slot_get_customer_info_response)
    
    if len(email_temp)!=0:
        slot_email = email_temp[0]
    else:
        slot_email = "NoEmailMapped@noemail.com"
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    slot_req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    txt=f"""<onet:GenerateOneTimePasswordRequest 	xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:onet="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/OneTimePasswordAuthentication" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
    <mes:MessageHeader>
    <mes:ServiceId>2540</mes:ServiceId>
    <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
    <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
    <mes:RequestID>{slot_req_id}</mes:RequestID>
    <mes:TimeStamp>20170129</mes:TimeStamp>
    <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
    <mes:MessageStatus>Y</mes:MessageStatus>
    <DigitalSignature/>
    </mes:MessageHeader>
    <onet:MessageRequestBody>
    <onet:OTPReqDetails>
    <onet:TransactionReferenceNumber>{slot_req_id}</onet:TransactionReferenceNumber>
    <onet:ChannelIdentifier>DPA</onet:ChannelIdentifier>
    <onet:CustomerNumber>{slot_user_cif}</onet:CustomerNumber>
    <onet:EmailID>{slot_email}</onet:EmailID>
    <onet:MobileNumber>{slot_rmn}</onet:MobileNumber>
    <onet:Language>ENG</onet:Language>
    <onet:Operation>SEND</onet:Operation>
    <onet:MessagePart1>OTP is</onet:MessagePart1>
    <onet:MessagePart2>{slot_otp_message}</onet:MessagePart2>
    </onet:OTPReqDetails>
    </onet:MessageRequestBody>
    </onet:GenerateOneTimePasswordRequest>
    """
    xml=xml_preprocess(txt)
    xml = xml.replace(slot_otp_message.replace(" ","")," "+slot_otp_message)
    xml = xml.replace("OTPis","OTP is")
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_generate_otp_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_generate_otp_request)
    
    
