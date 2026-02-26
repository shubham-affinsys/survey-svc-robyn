def run():
    global user_to_agent_message
    global user_to_agent_message
    global slot_send_chat_message_request
    global user_to_agent_message
    global user_to_agent_message
    global slot_user_cif
    global slot_email
    global slot_first_name
    global slot_first_name
    global slot_last_name
    global slot_user_cif
    global slot_rmn
    global user_to_agent_message
    global slot_secure_key
    global slot_user_id
    global user_to_agent_message
    global user_to_agent_message
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #print("calling send chat message")
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    def xml_cleanup(string):
        string = [x for x in string]
        invalid_literals = {"<":"&amp;lt; ",
            ">":"&amp;gt ",
            "\'":"&amp;apos; ",
            "\''":"&amp;quot; ",
            "&":"&amp;amp; "
        }
        for word in string:
            if word in invalid_literals.keys():
                string[string.index(word)] = invalid_literals[word]
        
        return("".join(string))
    user_to_agent_message = xml_cleanup(user_to_agent_message)
    user_to_agent_message = str(user_to_agent_message.encode('UTF-8'))[2:-1]
    
    SendChatMessageRequest = f"""
    <chat:SendChatMessageRequest
      xmlns:chat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/Chat"
      xmlns:chat1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ChatInformation"
      xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
      <mes:MessageHeader>
        <mes:ServiceId>2545</mes:ServiceId>
        <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
        <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
        <mes:RequestID>{req_id}</mes:RequestID>
        <mes:Language>Canonical</mes:Language>
        <mes:TimeStamp>20220214</mes:TimeStamp>
        <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
        <mes:MessageStatus>Y</mes:MessageStatus>
        <DigitalSignature/>
      </mes:MessageHeader>
      <chat:MessageRequestBody>
        <chat:ReqDetails>
          <chat1:ChatInformationReqDetails>
            <chat1:ChatInformation>
              <chat1:Authenticated>True</chat1:Authenticated>
              <chat1:CIF>{slot_user_cif}</chat1:CIF>
              <chat1:EmailAddress>{slot_email}</chat1:EmailAddress>
              <chat1:RequestType>send</chat1:RequestType>
              <chat1:ChatSubject>DPA</chat1:ChatSubject>
              <chat1:ChatAlias>{slot_first_name}</chat1:ChatAlias>
              <chat1:FirstName>{slot_first_name}</chat1:FirstName>
              <chat1:LastName>{slot_last_name}</chat1:LastName>
              <chat1:EmailAddress/>
              <chat1:Authenticated>True</chat1:Authenticated>
              <chat1:CIF>{slot_user_cif}</chat1:CIF>
              <chat1:MobileNumber>{slot_rmn}</chat1:MobileNumber>
              <chat1:Language>ENGLISH</chat1:Language>
              <chat1:MessageText>{user_to_agent_message}</chat1:MessageText>
              <chat1:SecureKey>{slot_secure_key}</chat1:SecureKey>
              <chat1:SessionID/>
              <chat1:UserID>{slot_user_id}</chat1:UserID>
              <chat1:TimeZoneOffSet>-204</chat1:TimeZoneOffSet>
            </chat1:ChatInformation>
          </chat1:ChatInformationReqDetails>
        </chat:ReqDetails>
      </chat:MessageRequestBody>
    </chat:SendChatMessageRequest>
    """
    xml = xml_preprocess(SendChatMessageRequest)
    xml = xml.replace(user_to_agent_message.replace(" ",""),user_to_agent_message)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_send_chat_message_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
