def run():
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_handle_connection_request
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_email
    global slot_email
    global slot_email
    global slot_first_name
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_last_name
    global slot_first_name
    global slot_user_cif
    global slot_first_name
    global slot_first_name
    global slot_last_name
    global slot_email
    global slot_rmn
    global slot_last_name
    global slot_first_name
    global slot_last_name
    global slot_first_name
    global slot_first_name
    global slot_last_name
    import re
    from datetime import datetime
    
    slot_get_customer_info_response = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    slot_get_customer_info_response = re.sub(r"</\w*?:", "</", slot_get_customer_info_response)
    
    slot_get_customer_info_response = slot_get_customer_info_response.replace("</EMailIAddresses>","</EMailIAddresses>\n")
    slot_get_customer_info_response = slot_get_customer_info_response.replace("<EMailIAddresses>","<EMailIAddresses>\n")
    slot_get_customer_info_response = slot_get_customer_info_response.replace("</Address>","</Address>\n")
    
    email_temp = re.findall(r'</EMailAddress><EMailAddress><Address>(.*)</Address>',slot_get_customer_info_response)
    print("email_temp==>",email_temp)
    # last_name = re.findall(r'<LastName>(.*)?</LastName>',slot_get_customer_info_response)
    # first_name = re.findall(r'<FirstName>(.*)?</FirstName>',slot_get_customer_info_response)
    
    # slot_last_name = last_name[0] if len(last_name)>0 else "Customer"
    # slot_first_name = first_name[0] if len(first_name)>0 else slot_last_name
    
    # name = re.findall(r'<LastName>(.*)</LastName><FirstName>(.*)</FirstName><MiddleName>(.*)</MiddleName><NickName>(.*)</NickName><InLanguage>ENGLISH</InLanguage>',slot_get_customer_info_response)
    
    # if len(name)!=0:
    #     slot_last_name = name[0][0]
    #     slot_first_name = name[0][1]
    # else:
    #     slot_last_name = "DIB User"
    #     slot_first_name = "DIB User"
    
    
    response_dict_bal=xml_to_dict(slot_get_customer_info_response)
    
    try:
        temp = get_value_of(response_dict_bal,"PersonName")
        if type(temp)!=list:
            name_dict = []
            name_dict.append(temp)
        else:
            name_dict = temp
        for i in name_dict:
            if i.get("InLanguage") == "ENGLISH":
                # slot_last_name = i.get("LastName","")
                # slot_first_name = i.get("FirstName",slot_last_name)
                slot_last_name = i.get("MiddleName","")
                slot_first_name = i.get("LastName",slot_last_name)
                break
            else:
                slot_last_name = ""
                slot_first_name = ""
    except:
        slot_last_name = ""
        slot_first_name = ""
    
    # code for Fname Lname change
    
    """try:
        temp = get_value_of(response_dict_bal,"PersonName")
        if type(temp)!=list:
            name_dict = []
            name_dict.append(temp)
        else:
            name_dict = temp
        for i in name_dict:
            if i.get("InLanguage") == "ENGLISH":
                last_name_xml = i.get("LastName","")
                first_name_xml = i.get("FirstName",last_name_xml)
                slot_first_name=""
                slot_last_name=""
                for j in [last_name_xml,first_name_xml]:
                    if j:
                        if j.endswith("FName"):
                            slot_first_name = j.replace("FName","")
                        elif j.endswith("LName"):
                            slot_last_name = j.replace("LName","")
                if slot_first_name=="":
                    if slot_last_name=="":
                        slot_last_name = str(last_name_xml)
                        slot_first_name = str(first_name_xml)
                    else:
                        slot_first_name = str(slot_last_name)
                break
    except:
        slot_last_name = ""
        slot_first_name = ""        
    """
    if not slot_email:
        slot_email = "NoEmailMapped@noemail.com"
    
    print("slot_email==>",slot_email)
    
    
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    HandleConnectionRequest = f"""
    <chat:HandleConnectionRequest
      xmlns:chat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/Chat"
      xmlns:chat1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ChatInformation"
      xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
      <mes:MessageHeader>
        <mes:ServiceId>2544</mes:ServiceId>
        <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
        <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
        <mes:RequestID>{req_id}</mes:RequestID>
        <mes:TimeStamp>20220218</mes:TimeStamp>
        <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
        <mes:MessageStatus>Y</mes:MessageStatus>
        <DigitalSignature/>
        <mes:Language>Canonical</mes:Language>
      </mes:MessageHeader>
      <chat:MessageRequestBody>
        <chat1:ChatInformationReqDetails>
          <chat1:ChatInformation>
            <chat1:Authenticated>True</chat1:Authenticated>
            <chat1:CIF>{slot_user_cif}</chat1:CIF>
            <chat1:RequestType>connect</chat1:RequestType>
            <chat1:ChatSubject>DPA</chat1:ChatSubject>
            <chat1:ChatAlias>{slot_first_name}</chat1:ChatAlias>
            <chat1:FirstName>{slot_first_name}</chat1:FirstName>
            <chat1:LastName>{slot_last_name}</chat1:LastName>
            <chat1:EmailAddress>{slot_email}</chat1:EmailAddress>
            <chat1:MobileNumber>{slot_rmn}</chat1:MobileNumber>
            <chat1:Language>ENGLISH</chat1:Language>
            <chat1:MessageText>PaymentIssue</chat1:MessageText>
            <chat1:SecureKey/>
            <chat1:SessionID/>
            <chat1:UserID/>
            <chat1:TimeZoneOffSet>-204</chat1:TimeZoneOffSet>
          </chat1:ChatInformation>
        </chat1:ChatInformationReqDetails>
      </chat:MessageRequestBody>
    </chat:HandleConnectionRequest>
    """
    xml = xml_preprocess(HandleConnectionRequest)
    xml = xml.replace(slot_first_name.replace(" ",""),slot_first_name)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_handle_connection_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
    
