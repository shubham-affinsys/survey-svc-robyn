def run():
    global slot_handle_disconnect_request
    global slot_user_cif
    global slot_email
    global slot_first_name
    global slot_first_name
    global slot_last_name
    global slot_rmn
    global slot_secure_key
    global slot_user_id
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    HandleDisConnectionRequest = f"""
    <chat:HandleDisConnectionRequest xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:chat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/Chat" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:chat1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ChatInformation">
       <mes:MessageHeader>
          <mes:ServiceId>2547</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>20220217</mes:TimeStamp>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
          </DigitalSignature>
          <mes:Language>Canonical</mes:Language>
       </mes:MessageHeader>
       <chat:MessageRequestBody>
          <chat:ReqDetails>
             <chat1:ChatInformationReqDetails>
                <chat1:ChatInformation>
                   <chat1:Authenticated>True</chat1:Authenticated>
                   <chat1:CIF>{slot_user_cif}</chat1:CIF>
                   <chat1:EmailAddress>{slot_email}</chat1:EmailAddress>
                   <chat1:RequestType>disconnect</chat1:RequestType>
                   <chat1:ChatSubject>DPA-Fraud</chat1:ChatSubject>
                   <chat1:ChatAlias>{slot_first_name}</chat1:ChatAlias>
                   <chat1:FirstName>{slot_first_name}</chat1:FirstName>
                   <chat1:LastName>{slot_last_name}</chat1:LastName>
                   <chat1:EmailAddress/>
                   <chat1:MobileNumber>{slot_rmn}</chat1:MobileNumber>
                   <chat1:Language>ENGLISH</chat1:Language>
                   <chat1:MessageText/>
                   <chat1:SecureKey>{slot_secure_key}</chat1:SecureKey>
                   <chat1:SessionID/>
                   <chat1:UserID>{slot_user_id}</chat1:UserID>
                   <chat1:TimeZoneOffSet>-204</chat1:TimeZoneOffSet>
                </chat1:ChatInformation>
             </chat1:ChatInformationReqDetails>
          </chat:ReqDetails>
       </chat:MessageRequestBody>
    </chat:HandleDisConnectionRequest>
    """
    xml=xml_preprocess(HandleDisConnectionRequest)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_handle_disconnect_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
