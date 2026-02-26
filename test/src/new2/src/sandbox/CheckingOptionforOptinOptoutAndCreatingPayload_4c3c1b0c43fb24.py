def run():
    global slot_reinput
    global slot_whatsapp_flag
    global slot_sms_flag
    global slot_phonecall_flag
    global slot_overall_flag
    global slot_email_flag
    global slot_user_opted_in_details
    global slot_user_opted_in_details
    global slot_user_opted_in_details
    global slot_user_opted_in_details
    global slot_customer_type_core
    global channel_id
    global slot_user_cif
    global slot_chosen_service
    global slot_reinput
    global slot_rmn
    global slot_optin_optput_request
    global slot_optin_choice
    global slot_chosen_service
    global slot_reinput
    global slot_reinput
    global slot_overall_flag
    global slot_sms_flag
    global slot_email_flag
    global slot_phonecall_flag
    global slot_whatsapp_flag
    global slot_chosen_service
    global slot_overall_flag
    global slot_chosen_service
    global slot_overall_flag
    global slot_overall_flag
    global slot_sms_flag
    global slot_email_flag
    global slot_phonecall_flag
    global slot_whatsapp_flag
    global slot_user_cif
    global slot_email_flag
    global slot_overall_flag
    global slot_phonecall_flag
    global slot_sms_flag
    global slot_whatsapp_flag
    global slot_chosen_service
    global slot_sms_flag
    global slot_chosen_service
    global slot_sms_flag
    global slot_rmn
    global slot_chosen_service
    global slot_email_flag
    global slot_chosen_service
    global slot_email_flag
    global slot_chosen_service
    global slot_phonecall_flag
    global slot_whatsapp_flag
    global slot_chosen_service
    global slot_phonecall_flag
    global slot_whatsapp_flag
    # print(f"slot_optin_choice ===> {slot_optin_choice}, slot_chosen_service ===> {slot_chosen_service}")
    # print(f"User Mobile number ====> {slot_rmn}")
    # print(f"Original user optedin details ===> {slot_user_opted_in_details}")
    slot_reinput = "no"
    slot_whatsapp_flag = slot_user_opted_in_details["WhatsappFlagStatus"]
    slot_sms_flag = slot_user_opted_in_details["SMSFlagStatus"]
    slot_phonecall_flag = slot_user_opted_in_details["PhoneCallFlagStatus"]
    slot_overall_flag = ""
    slot_email_flag = slot_user_opted_in_details["EmailFlagStatus"]
    
    tmp_mobile = ""
    
    if slot_customer_type_core == "ntb":
        tmp_mobile = channel_id
        slot_user_cif = ""
    else:
        pass
    
    if slot_chosen_service in ["all", "sms", "email", "phone", "whatsapp"]:
        # print("user input is a valid choice..")
        if slot_optin_choice == "optin":
            if slot_chosen_service == "all":
                slot_overall_flag = "Yes"
            elif slot_chosen_service == "sms":
                slot_sms_flag = "Yes"
            elif slot_chosen_service == "email":
                slot_email_flag = "Yes"
            elif slot_chosen_service == "phone":
                slot_phonecall_flag = "Yes"
            else:
                slot_whatsapp_flag = "Yes"
        else:
            if slot_chosen_service == "all":
                slot_overall_flag = "No"
            elif slot_chosen_service == "sms":
                slot_sms_flag = "No"
            elif slot_chosen_service == "email":
                slot_email_flag = "No"
            elif slot_chosen_service == "phone":
                slot_phonecall_flag = "No"
            else:
                slot_whatsapp_flag = "No"
    
    elif slot_chosen_service == "cancel":
        slot_reinput = "cancel"
    
    else:
        slot_reinput = "yes"
        
    if slot_reinput == "no":
        # print(f"user had chosen to {slot_optin_choice} for {slot_chosen_service} service....")
        # print(f"User RMN ====> {slot_rmn}")
        slot_rmn = "+" + slot_rmn.replace("+", "")
        
        from datetime import datetime
        req_id = str(int(datetime.now().timestamp() * 1000000))
        xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
        time_stamp = datetime.today().strftime('%Y%m%d')
        privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
        
        if slot_overall_flag == "Yes":
            # print("user wants to opt in for all services...")
            slot_sms_flag = "Yes"
            slot_email_flag = "Yes"
            slot_phonecall_flag = "Yes"
            slot_whatsapp_flag = "Yes"
        elif slot_overall_flag == "No":
            # print("user wants to optout of all services...")
            slot_sms_flag = "No"
            slot_email_flag = "No"
            slot_phonecall_flag = "No"
            slot_whatsapp_flag = "No"
        
        optin_optput_text = f"""<upd:UpdateOptinOptoutRequest>
           <upd:MessageRequestHeader>
              <mes:ServiceId xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6312</mes:ServiceId>
              <mes:ServiceRequestorId xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</mes:ServiceRequestorId>
              <mes:ServiceProviderId xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">CRM</mes:ServiceProviderId>
              <mes:RequestID xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{xref}</mes:RequestID>
              <mes:SecurityInfo xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
              <mes:TimeStamp xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</mes:TimeStamp>
              <mes:RequestLifeCycleStage xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</mes:RequestLifeCycleStage>
              <mes:MessageStatus xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
        	<mes:Language xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</mes:Language>
              <DigitalSignature/>
           </upd:MessageRequestHeader>
           <upd:MessageRequestBody>
              <upd:CoorelationId>1D35A3F4F0014522</upd:CoorelationId>
              <upd:CIF>{slot_user_cif}</upd:CIF>
              <upd:CommunicationChannel>WhatsApp</upd:CommunicationChannel>
              <upd:Email></upd:Email>
              <upd:EmailFlagStatus>{slot_email_flag}</upd:EmailFlagStatus>
              <upd:MobileNumber>{tmp_mobile}</upd:MobileNumber>
              <upd:OverallFlagStatus>{slot_overall_flag}</upd:OverallFlagStatus>
              <upd:PhoneCallFlagStatus>{slot_phonecall_flag}</upd:PhoneCallFlagStatus>
              <upd:SMSFlagStatus>{slot_sms_flag}</upd:SMSFlagStatus>
              <upd:WhatsappFlagStatus>{slot_whatsapp_flag}</upd:WhatsappFlagStatus>
           </upd:MessageRequestBody>
        </upd:UpdateOptinOptoutRequest>"""
        xml=xml_preprocess(optin_optput_text)
        from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
        slot_optin_optput_request=str(DigitalSignatureClient3(xml,privkey))
        # print("slot_optin_optput_request ------------------------>",slot_optin_optput_request)
    
    # print("slot_reinput ===> ", slot_reinput)
        
