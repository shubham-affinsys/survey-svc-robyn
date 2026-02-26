def run():
    global slot_rmn
    global slot_user_email
    global slot_optin_optput_inquiry_request
    global slot_customer_type_core
    global channel_id
    global slot_user_cif
    global slot_user_cif
    global slot_rmn
    slot_rmn = "+" + slot_rmn.replace("+", "")
    from datetime import datetime
    req_id = str(int(datetime.now().timestamp() * 1000000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    slot_user_email = ""
    
    tmp_mobile = ""
    
    if slot_customer_type_core == "ntb":
        tmp_mobile = channel_id
        slot_user_cif = ""
    else:
        pass
    
    # optin_optput_inquiry = f"""<inq:InquireCustomerConsentRequest>
    #          <inq:MessageRequestHeader>
    #             <mes:ServiceId>6313</mes:ServiceId>
    #             <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
    #             <mes:ServiceProviderId>CRM</mes:ServiceProviderId>
    #             <mes:RequestID>{req_id}</mes:RequestID>
    #             <mes:SecurityInfo/>
    #             <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
    #             <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
    #             <mes:MessageStatus/>
    #             <DigitalSignature/>
    #          </inq:MessageRequestHeader>
    #          <inq:MessageRequestBody>
    #             <inq:CoorelationId>1D35A3F4F0014522</inq:CoorelationId>
    #             <inq:CIF>{slot_user_cif}</inq:CIF> 
    #             <inq:CommunicationChannel>DPA</inq:CommunicationChannel>
    #             <inq:EmiratesId></inq:EmiratesId>
    #             <inq:Email>{slot_user_email}</inq:Email>
    #             <inq:MobileNumber>{slot_rmn}</inq:MobileNumber>
    #          </inq:MessageRequestBody>
    #       </inq:InquireCustomerConsentRequest>"""
    
    optin_optput_inquiry = f"""<inq:InquireCustomerConsentRequest>
             <inq:MessageRequestHeader>
                <mes:ServiceId>6313</mes:ServiceId>
                <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
                <mes:ServiceProviderId>CRM</mes:ServiceProviderId>
                <mes:RequestID>{req_id}</mes:RequestID>
                <mes:SecurityInfo/>
                <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
                <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
                <mes:MessageStatus/>
                <mes:Language>Canonical</mes:Language>
                <DigitalSignature/>
             </inq:MessageRequestHeader>
             <inq:MessageRequestBody>
                <inq:CoorelationId>1D35A3F4F0014522</inq:CoorelationId>
                <inq:CIF>{slot_user_cif}</inq:CIF> 
                <inq:CommunicationChannel>WhatsApp</inq:CommunicationChannel>
                <inq:EmiratesId></inq:EmiratesId>
                <inq:Email></inq:Email>
                <inq:MobileNumber>{tmp_mobile}</inq:MobileNumber>
             </inq:MessageRequestBody>
          </inq:InquireCustomerConsentRequest>"""
    
    xml=xml_preprocess(optin_optput_inquiry)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_optin_optput_inquiry_request=str(DigitalSignatureClient3(xml,privkey))
    # print("slot_optin_optput_inquiry_request ------------------------>",slot_optin_optput_inquiry_request)
