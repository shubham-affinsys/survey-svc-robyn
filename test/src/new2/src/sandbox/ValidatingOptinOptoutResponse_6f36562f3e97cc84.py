def run():
    global slot_abort
    global interactive_list_subtitle
    global slot_optin_optput_inquiry_response
    global slot_optin_choice
    global slot_interactive_list_title
    global slot_interactive_list_title
    global slot_msg
    global slot_final_log_to_producer
    global slot_abort
    global slot_optin_options_buttons
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optout_options
    global slot_user_opted_in_details
    global slot_optin_choice
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global channel_id
    global slot_optin_choice
    global channel_id
    global channel_id
    global slot_optout_options
    global slot_optin_options
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_optout_options
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optin_options_buttons
    global slot_optin_options
    global channel_id
    global slot_optout_options
    global channel_id
    global slot_optout_options
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optin_options_buttons
    global slot_optout_options
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optin_options_buttons
    global slot_optout_options
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optin_options_buttons
    global slot_optout_options
    global slot_optout_options_buttons
    global slot_optin_options
    global slot_optin_options_buttons
    # # print(f"slot_optin_optput_inquiry_response ====> {slot_optin_optput_inquiry_response}")
    
    # slot_optin_optput_inquiry_response = """<?xml version="1.0" encoding="UTF-8"?>
    # <soapenv:Envelope
    #   xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    #   <env:Header
    #     xmlns:wsa="http://www.w3.org/2005/08/addressing"
    #     xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    #     <wsa:MessageID>urn:C5A9CFA09FB511ECBFCF9527B33B82EF</wsa:MessageID>
    #     <wsa:ReplyTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">K30000yr400000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-09T18:32:39.235+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:ReplyTo>
    #     <wsa:FaultTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">K30000yr400000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-09T18:32:39.235+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:FaultTo>
    #   </env:Header>
    #   <env:Body
    #     xmlns:wsa="http://www.w3.org/2005/08/addressing"
    #     xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    #     <InquireCustomerConsentResponse
    #       xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/GetErrorCode"
    #       xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/CPR/InquireCustomerConsent"
    #       xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/CPR/InquireCustomerConsent">
    #       <inp1:MessageResponseHeader>
    #         <ns0:ServiceId
    #           xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6313
    #         </ns0:ServiceId>
    #         <ns0:ServiceRequestorId
    #           xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    #         </ns0:ServiceRequestorId>
    #         <ns0:ServiceProviderId
    #           xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">CRM
    #         </ns0:ServiceProviderId>
    #         <ns0:RequestID
    #           xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1646831390768122
    #         </ns0:RequestID>
    #         <Language
    #           xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
    #           <ns0:TimeStamp
    #             xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220309
    #           </ns0:TimeStamp>
    #           <ns0:MessageStatus
    #             xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    #           </ns0:MessageStatus>
    #         </inp1:MessageResponseHeader>
    #         <inp1:MessageResponseBody>
    #           <inp1:CrmGuid>00000000-0000-0000-0000-000000000000</inp1:CrmGuid>
    #           <inp1:StatusCode>SOA-000000</inp1:StatusCode>
    #           <inp1:StatusDescription>Success</inp1:StatusDescription>
    #           <inp1:OperationStatus>true</inp1:OperationStatus>
    #           <inp1:ServiceReturnDescription/>
    #           <inp1:isSuccess>true</inp1:isSuccess>
    #           <inp1:ConsentFlag>No</inp1:ConsentFlag>
    #           <inp1:ConsentStatus>Active</inp1:ConsentStatus>
    #           <inp1:EmailFlagStatus>No</inp1:EmailFlagStatus>
    #           <inp1:LastModifiedOn/>
    #           <inp1:PhoneCallFlagStatus>No</inp1:PhoneCallFlagStatus>
    #           <inp1:PopUpDays>1</inp1:PopUpDays>
    #           <inp1:PopUpFlag>Yes</inp1:PopUpFlag>
    #           <inp1:RecordId>00000000-0000-0000-0000-000000000000</inp1:RecordId>
    #           <inp1:SMSFlagStatus>Yes</inp1:SMSFlagStatus>
    #           <inp1:WhatsappFlagStatus>Yes</inp1:WhatsappFlagStatus>
    #         </inp1:MessageResponseBody>
    #       </InquireCustomerConsentResponse>
    #     </env:Body>
    #   </soapenv:Envelope>"""
    
    res = remove_namespace(slot_optin_optput_inquiry_response)
    # print(json.dumps(res, indent=4))
    temp_res = res["Envelope"]["Body"]["InquireCustomerConsentResponse"]
    slot_abort = "yes"
    #slot_msg = "Unable to process your request. Please try after some time."
    # slot_interactive_list_title = "Optin"
    # interactive_list_subtitle = ""
    interactive_list_subtitle = ""
    
    
    if slot_optin_choice == "optin":
        slot_interactive_list_title = "Opt In"
    
    else:
        slot_interactive_list_title = "Opt Out"
    
    
        
    if temp_res.get("FaultDetails"):
        # print("failed....")
        
        slot_msg = temp_res["FaultDetails"]["ErrorDescription"]
    
        if slot_optin_choice == "optin":
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","OptIn Inquiry API Failed")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","OptIn Inquiry API Failed")
        else:
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","OptOut Inquiry API Failed")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","OptOut Inquiry API Failed")
        slot_final_log_to_producer = log_stage("Final Response","System Aborted",None)
        # print(slot_msg)
    else:
        # print(f"User has chosen to ===> {slot_optin_choice}")
        # print("got details...")
        slot_abort = "no"
        user_opted_in_list = {
            "EmailFlagStatus": temp_res["MessageResponseBody"]["EmailFlagStatus"],
            "PhoneCallFlagStatus": temp_res["MessageResponseBody"]["PhoneCallFlagStatus"],
            "SMSFlagStatus": temp_res["MessageResponseBody"]["SMSFlagStatus"],
            "WhatsappFlagStatus": temp_res["MessageResponseBody"]["WhatsappFlagStatus"]
        }
        slot_optin_options_buttons = []
        slot_optout_options_buttons = []
        slot_optin_options = []
        slot_optout_options = []
    
        for k,v in user_opted_in_list.items():
            if k == "EmailFlagStatus":
                # print("checking email flag...")
                if v == "Yes":
                    slot_optout_options.append("email")
                    slot_optout_options_buttons.append({
                            "title": "Email",
                            "payload": "email",
                            "description":"",
                            "type": "payload"
                        })
                else:
                    slot_optin_options.append("email")
                    slot_optin_options_buttons.append({
                            "title": "Email",
                            "payload": "email",
                            "description":"",
                            "type": "payload"
                        })
            elif k == "PhoneCallFlagStatus":
                # print("checking phone flag...")
                if v == "Yes":
                    slot_optout_options.append("phone")
                    slot_optout_options_buttons.append({
                            "title": "Phone Call",
                            "payload": "phone",
                            "description":"",
                            "type": "payload"
                        })
                else:
                    slot_optin_options.append("phone")
                    slot_optin_options_buttons.append({
                            "title": "Phone Call",
                            "payload": "phone",
                            "description":"",
                            "type": "payload"
                        })
            elif k == "SMSFlagStatus":
                # print("checking sms flag...")
                if v == "Yes":
                    slot_optout_options.append("sms")
                    slot_optout_options_buttons.append({
                            "title": "SMS",
                            "payload": "sms",
                            "description":"",
                            "type": "payload"
                        })
                else:
                    slot_optin_options.append("sms")
                    slot_optin_options_buttons.append({
                            "title": "SMS",
                            "payload": "sms",
                            "description":"",
                            "type": "payload"
                        })
            elif k == "WhatsappFlagStatus":
                # print("checking whatsapp flag...")
                if v == "Yes":
                    slot_optout_options.append("whatsapp")
                    slot_optout_options_buttons.append({
                            "title": "Whatsapp",
                            "description":"",
                            "payload": "whatsapp",
                            "type": "payload"
                        })
                else:
                    slot_optin_options.append("whatsapp")
                    slot_optin_options_buttons.append({
                            "title": "Whatsapp",
                            "description":"",
                            "payload": "whatsapp",
                            "type": "payload"
                        })
    
        if len(slot_optout_options) > 1:
            slot_optout_options.append("all")
            slot_optout_options_buttons.append({
                    "title": "All Services",
                    "description":"",
                    "payload": "all",
                    "type": "payload"
                })
        if len(slot_optin_options) > 1:
            slot_optin_options.append("all")
            slot_optin_options_buttons.append({
                    "title": "All Services",
                    "description":"",
                    "payload": "all",
                    "type": "payload"
                })
        # print("slot_optin_options ==> ", slot_optin_options)
        # print("slot_optin_options_buttons ==> ", slot_optin_options_buttons)
        # print("==================================")
        # print("slot_optout_option ==> ", slot_optout_options)
        # print("slot_optout_options_buttons ==> ", slot_optout_options_buttons)
        slot_user_opted_in_details = user_opted_in_list
        # print(f"User OptIn Details =====> {slot_user_opted_in_details}")
        
        
        if slot_optin_choice == "optin":
            if len(slot_optin_options) == 0:
                slot_abort = "yes"
                # print("user has already opted for all services...")
                slot_msg = "Hey! you have already opted in for all services."
                #slot_final_log_to_producer = log_stage("Final Response","No Option To OptIn")
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Option To OptIn")
        else:
            if len(slot_optout_options) == 0:
                slot_abort = "yes"
                # print("user has not opted for any services to opt out ...")
                slot_msg = "Hey! You have already opted Out for all services."
                #slot_final_log_to_producer = log_stage("Final Response","No Option To Optout")
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Option To Optout")
    
    # print(f"Slot Message ====> {slot_msg}")
        
        
