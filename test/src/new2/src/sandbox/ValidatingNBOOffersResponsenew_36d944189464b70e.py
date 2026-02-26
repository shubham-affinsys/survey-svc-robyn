def run():
    global slot_user_selected_offer
    global slot_abort
    global slot_msg
    global slot_offers_length
    global slot_offers_buttons_list
    global slot_offers_length
    global slot_offers_length
    global slot_offers_length
    global slot_offers_length
    global slot_total_offers_available
    global api_status_code
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_offers_dict
    global slot_abort
    global slot_etb_menu_btn_list
    global slot_nbo_offer_response
    global slot_total_offers_available
    global slot_offers_length
    global slot_total_offers_available
    global slot_offers_length
    global slot_offers_length
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global channel_id
    global slot_offers_length
    global slot_abort
    global slot_offers_length
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_length
    global slot_abort
    global slot_offers_length
    global slot_user_offers_dict
    global slot_offers_length
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_user_offers_dict
    global slot_offers_length
    global slot_total_offers_available
    global slot_offers_length
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_offers_length
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_offers_length
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_offers_length
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_user_selected_offer
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_offers_buttons_list
    global slot_total_offers_available
    global slot_offers_buttons_list
    global slot_offers_buttons_list
    # print("NBO Offers API status code ===> ", api_status_code)
    # print("NBO Offers API response ===> ", slot_nbo_offer_response)
    # slot_nbo_offer_response = """<?xml version="1.0" encoding="UTF-8"?>
    # <soapenv:Envelope
    #     xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    #     <env:Header
    #         xmlns:wsa="http://www.w3.org/2005/08/addressing"
    #         xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    #         <wsa:MessageID>urn:FE388F60A41911ECAF58E73D2DE115F2</wsa:MessageID>
    #         <wsa:ReplyTo>
    #             <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #             <wsa:ReferenceParameters>
    #                 <instra:tracking.ecid
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Du4000^_500000000
    #                 </instra:tracking.ecid>
    #                 <instra:tracking.compositeInstanceCreatedTime
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-15T08:40:08.616+04:00
    #                 </instra:tracking.compositeInstanceCreatedTime>
    #             </wsa:ReferenceParameters>
    #         </wsa:ReplyTo>
    #         <wsa:FaultTo>
    #             <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #             <wsa:ReferenceParameters>
    #                 <instra:tracking.ecid
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Du4000^_500000000
    #                 </instra:tracking.ecid>
    #                 <instra:tracking.compositeInstanceCreatedTime
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-15T08:40:08.616+04:00
    #                 </instra:tracking.compositeInstanceCreatedTime>
    #             </wsa:ReferenceParameters>
    #         </wsa:FaultTo>
    #     </env:Header>
    #     <env:Body
    #         xmlns:wsa="http://www.w3.org/2005/08/addressing"
    #         xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    #         <PreFetchDetailsResponse
    #             xmlns:pre="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService"
    #             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PreFetchService">
    #             <pre:MessageResponseHeader>
    #                 <ns7:ServiceId
    #                     xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">9551
    #                 </ns7:ServiceId>
    #                 <ns7:ServiceRequestorId
    #                     xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    #                 </ns7:ServiceRequestorId>
    #                 <ns7:ServiceProviderId
    #                     xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
    #                 </ns7:ServiceProviderId>
    #                 <ns7:RequestID
    #                     xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1647319208289
    #                 </ns7:RequestID>
    #                 <Language
    #                     xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
    #                     <ns7:TimeStamp
    #                         xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220315
    #                     </ns7:TimeStamp>
    #                     <ns7:RequestLifeCycleStage
    #                         xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    #                     </ns7:RequestLifeCycleStage>
    #                     <ns7:MessageStatus
    #                         xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    #                     </ns7:MessageStatus>
    #                 </pre:MessageResponseHeader>
    #                 <pre:MessageResponseBody>
    #                     <pre:ReturnCodeDetails>
    #                         <pre:StatusCode>GTW00000000</pre:StatusCode>
    #                         <pre:StatusDesc>Success</pre:StatusDesc>
    #                     </pre:ReturnCodeDetails>
    #                     <pre:GetOfferDetails>
    #                         <pre:OfferInformation>
    #                             <pre:CustomerNo>0005159</pre:CustomerNo>
    #                             <pre:EligibleAmount>0</pre:EligibleAmount>
    #                             <pre:OtherAmount/>
    #                             <pre:CampignCode>CMP301-05</pre:CampignCode>
    #                             <pre:CampaignName>Credit Card EPP Stimulation</pre:CampaignName>
    #                             <pre:CampaignStartDate>2022-03-08T00:00:00.000+04:00</pre:CampaignStartDate>
    #                             <pre:CampaignEndDate>2022-03-30T00:00:00.000+04:00</pre:CampaignEndDate>
    #                             <pre:ProductOffer>CC</pre:ProductOffer>
    #                             <pre:SubProduct01>EPP</pre:SubProduct01>
    #                             <pre:SubProduct02/>
    #                             <pre:SubProduct03/>
    #                             <pre:SubProduct04/>
    #                             <pre:LeadPriority>1</pre:LeadPriority>
    #                             <pre:CustomerResponse/>
    #                             <pre:ResponseDateTime/>
    #                             <pre:ChannelName>APP</pre:ChannelName>
    #                             <pre:BalDate>2022-03-08T00:00:00.000+04:00</pre:BalDate>
    #                             <pre:RField1/>
    #                             <pre:RField2/>
    #                             <pre:RField3/>
    #                             <pre:RField4/>
    #                             <pre:RField5/>
    #                             <pre:RField6/>
    #                             <pre:RField7/>
    #                             <pre:RField8/>
    #                             <pre:RField9/>
    #                             <pre:RField10/>
    #                         </pre:OfferInformation>
    #                     </pre:GetOfferDetails>
    #                 </pre:MessageResponseBody>
    #             </PreFetchDetailsResponse>
    #         </env:Body>
    #     </soapenv:Envelope>"""
    
    
    slot_user_selected_offer = ""
    slot_abort = "no"
    slot_msg = ""
    # print("Offers dict before NBO ===> ", slot_user_offers_dict)
    # print("slot_total_offers_available ===> ", slot_total_offers_available)
    slot_offers_length = len(slot_total_offers_available)
    slot_offers_buttons_list = []
    if api_status_code == 200:
        temp_details = remove_namespace(slot_nbo_offer_response)
        offer_details = temp_details['Envelope']['Body']["PreFetchDetailsResponse"]["MessageResponseBody"]
        if offer_details["ReturnCodeDetails"]["StatusDesc"].lower() == "success":
            # print("parsing offers...")
            offers = offer_details["GetOfferDetails"]["OfferInformation"]
            # print(json.dumps(offers, indent=4))
            if type(offers) is list:
                # print("found multiple offers.. looping for cards")
                for offer in offers:
                    # print(offer)
                    if offer["SubProduct01"].upper() == "COC":
                        slot_total_offers_available.append("COC")
                        slot_user_offers_dict[str(slot_offers_length)] = offer
                        slot_offers_length += 1
                        # print("found cash on card for user...")
                        #if not offer["EligibleAmount"] or float(offer["EligibleAmount"]) < 1000:
                        #    pass
                        #else:
                            
                    elif offer["SubProduct01"].upper() == "EPP":
                        slot_total_offers_available.append("EPP")
                        slot_user_offers_dict[str(slot_offers_length)] = offer
                        slot_offers_length += 1
                        # print("found easy payment plan offer..")
                        #if not offer["EligibleAmount"] or float(offer["EligibleAmount"]) < 1000
                        #    pass
                        #else:
                            
                # print("final cards.... ", slot_user_offers_dict)
            else:
                # print("single offer.. checking for valid offers..")
                if offers["SubProduct01"].upper() == "COC":
                    slot_total_offers_available.append("COC")
                    slot_user_offers_dict[str(slot_offers_length)] = offers
                    slot_offers_length += 1
                    # print("found cash on card for user...")
                    #if not offers["EligibleAmount"] or float(offers["EligibleAmount"]) < 1000:
                    #    pass
                    #else:
        
                elif offers["SubProduct01"].upper() == "EPP":
                    slot_total_offers_available.append("EPP")
                    slot_user_offers_dict[str(slot_offers_length)] = offers
                    slot_offers_length += 1
                    # print("found easy payment plan offer..")
                    #if not offers["EligibleAmount"] or float(offers["EligibleAmount"]) < 1000:
                    #    pass
                    #else:
     
        # else:
            # print("no offers found...")
            #slot_final_log_to_producer = log_stage("Final Response","No Offers Available")
            # slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Offers Available")
    
    else:
        pass
        # print("nbo offers api failed....")
        # if len(slot_user_offers_dict) == 0:
        #     slot_abort = "yes"
        #     slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        # #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","NBO Offer API Failed")
        # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","NBO Offer API Failed")
    
    slot_offers_length = len(slot_total_offers_available)
    
    slot_total_offers_available.append("apply_auto_finance")
    slot_user_offers_dict[str(slot_offers_length)] = "Apply Auto Finance"
    slot_offers_length += 1
    
    slot_total_offers_available.append("resume_auto_finance")
    slot_user_offers_dict[str(slot_offers_length)] = "Resume Auto Finance"
    slot_offers_length += 1
    
    sia_index = None
    for index,offer in enumerate(slot_total_offers_available):
        if offer.upper() == "SIA":
            sia_index = index
    if sia_index is not None:
        slot_total_offers_available.append(slot_total_offers_available.pop(sia_index))
    
    
    slot_offers_length = len(slot_user_offers_dict)
    # print("slot_offers_length ==> ", slot_offers_length)
    # print("final slot_user_offers_dict ===> ", slot_user_offers_dict)
    if slot_abort == "no":
        if slot_offers_length == 0:
            # print("no cards found...")
            slot_abort = "yes"
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            #slot_final_log_to_producer = log_stage("Final Response","No Offers Available")
            #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Offers Available")
        
        elif slot_offers_length == 1:
            # print("user has only one offer....")
            slot_abort = "no"
            # slot_user_selected_offer = slot_total_offers_available[0]
            if slot_total_offers_available[0] == "PAC":
                slot_user_selected_offer = "pac"
            elif slot_total_offers_available[0] == "CCSTL":
                slot_user_selected_offer = "ccstl"
            elif slot_total_offers_available[0] == "COC":
                slot_user_selected_offer = "cash card"
            elif slot_total_offers_available[0] == "PF":
                slot_user_selected_offer = "pf"
            elif slot_total_offers_available[0] == "PFSTL":
                slot_user_selected_offer = "pfstl"
            elif slot_total_offers_available[0] == "PFTOPUP":
                slot_user_selected_offer = "pftopup"
            elif slot_total_offers_available[0] == "PFTOPUPSTL":
                slot_user_selected_offer = "pftopupstl"
            elif slot_total_offers_available[0] == "SIA":
                slot_user_selected_offer = "sia"
            elif slot_total_offers_available[0] == "EPP":
                slot_user_selected_offer = "easy payment plan"
            elif slot_total_offers_available[0] == "apply_auto_finance":
                slot_user_selected_offer = "auto finance"
            else:
                slot_user_selected_offer = "resume"
    
        elif slot_offers_length > 1:
            slot_abort="no"
            # print("user has multiple offers...")
            for i in range(len(slot_total_offers_available)):
                if slot_total_offers_available[i] == "PAC":
                    slot_offers_buttons_list.append({
                        "title": "Credit Card              ",
                        "payload": "pac",
                        #"payload": "pre approved credit card",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "CCSTL":
                    slot_offers_buttons_list.append({
                        "title": "Credit Card              ",
                        "payload": "ccstl",
                        #"payload": "pre approved credit card",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "COC":
                    slot_offers_buttons_list.append({
                        "title": "Cash on your Credit Card ",
                        "payload": "cash card",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "PF":
                    slot_offers_buttons_list.append({
                        "title": "Personal Finance          ",
                        "payload": "pf",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "PFSTL":
                    slot_offers_buttons_list.append({
                        "title": "Personal Finance          ",
                        "payload": "pfstl",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "PFTOPUP":
                    slot_offers_buttons_list.append({
                        "title": "Personal Finance Topup    ",
                        "payload": "pftopup",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "PFTOPUPSTL":
                    slot_offers_buttons_list.append({
                        "title": "Personal Finance Topup    ",
                        "payload": "pftopupstl",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "EPP":
                    slot_offers_buttons_list.append({
                        "title": "Easy Payment Plan         ",
                        "payload": "easy payment plan",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "SIA":
                    slot_offers_buttons_list.append({
                        "title": "Flexi Salary          ",
                        "payload": "flexi_salary",
                        "type": "payload"
                        })
                elif slot_total_offers_available[i] == "apply_auto_finance":
                    slot_offers_buttons_list.append({
                        "title": "Apply Auto Finance        ",
                        "payload": "auto finance",
                        "type": "payload"
                        })
                else:
                    slot_offers_buttons_list.append({
                        "title": "Resume Auto Finance       ",
                        "payload": "resume",
                        "type": "payload"
                        })
    
            # print("Offers list ===> ", json.dumps(slot_user_offers_dict, indent=4))
            # print("Offers buttons ===> ", json.dumps(slot_offers_buttons_list, indent=4))
    
    # print("Offers list ===> ", slot_offers_buttons_list)
    # print("slot_total_offers_available ====>",slot_total_offers_available)
    # print("slot_offers_length ===> ", slot_offers_length)
    # print("slot_total_offers_available after nbo processing ===> ", slot_total_offers_available)
    # print("slot_user_offers_dict ===> ", slot_user_offers_dict)
    # # print("api_status_code",api_status_code)
    # slot_abort = "no"
    # slot_pac_user_offers_dict = {}
    # slot_total_offers_available = []
    
    # if api_status_code == 200:
    #     # print("Offers response.... ",  slot_my_offer_res)
    #     temp_details = remove_namespace(slot_my_offer_res)
    #     offer_details = temp_details['Envelope']['Body']["PreFetchDetailsResponse"]["MessageResponseBody"]
    #     if offer_details["ReturnCodeDetails"]["StatusDesc"].lower() == "success":
    #         # print("parsing offers...")
    #         offers = offer_details["GetOfferDetails"]["OfferInformation"]
    #         i = 1
    #         if type(offers) is list:
    #             # print("found multiple offers.. looping for cards")
    #             for offer in offers:
    #                 if offer["OfferType"].upper() == "CARDS":
    #                     # print("found card offer for user...")
    #                     slot_pac_user_offers_dict[str(i)] = offer
    #                 i += 1
    #                 break
    #             # print("final cards.... ", slot_pac_user_offers_dict)
    #         else:
    #             # print("single offer.. checking for cards..")
    #             if offers["OfferType"].upper() == "CARDS":
    #                 # print("found single card...")
    #                 slot_pac_user_offers_dict[str(i)] = offers
    
    #         slot_pac_offers_length = len(slot_pac_user_offers_dict)
    #         if slot_pac_offers_length == 0:
    #             # print("no cards found...")
    #             # slot_abort = "yes"
    #             # slot_msg = "Unfortunately there are no offers available to you. Please try again later."
    #         else:
    #             # print("user has only one card pre approved card...")
    
    #         if slot_pac_user_offers_dict:
    #             slot_total_offers_available.append("PAC")
    #         # print("Offers dict ===> ", json.dumps(slot_pac_user_offers_dict, indent=4))
    #     else:
    #         # print("no offers found...")
    #         slot_msg = "Unfortunately there are no offers available to you. Please try again later."
    # else:
    #     # print("pre approved cards api status code... ", api_status_code)
    
    # slot_pac_offers_length = len(slot_pac_user_offers_dict)
    # # print("slot_total_offers_available ===> ", slot_total_offers_available)
    # # print("slot_pac_user_offers_dict ===> ", slot_pac_user_offers_dict)
    # # print("slot_pac_offers_length ===> ", slot_pac_offers_length)
    slot_offers_buttons_list.extend(slot_etb_menu_btn_list)
    
