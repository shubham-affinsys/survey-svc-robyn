def run():
    global slot_abort
    global slot_msg
    global slot_card_replace_response
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_msg
    global channel_id
    global channel_id
    slot_abort = "yes"
    slot_msg = ""
    
    # def get_element_from_dict(obj, key):
    #     """
    #     This function takes a dictionary and a key as inputs. Will return the value of the key if found
    #     else None will be returned (iterative search for a given key)
    #     """
    #     if key in obj:
    #         return obj[key]
    #     for k, v in obj.items():
    #         if isinstance(v, dict):
    #             item = get_element_from_dict(v, key)
    #             if item is not None:
    #                 return item
    
    # print(f"BLOCK CARD RESPONSE ===> {slot_card_block_response}")
    # slot_card_block_response = """<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    
    #   <env:Header xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    
    #       <wsa:Action>http://xmlns.soa.dib.ae/wsdl/CardService/updateCard</wsa:Action>
    
    #       <wsa:MessageID>urn:2fbfe649-3ffb-11ed-affe-0021f68ea719</wsa:MessageID>
    
    #       <wsa:ReplyTo>
    
    #          <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    
    #          <wsa:ReferenceParameters>
    
    #             <instra:tracking.ecid xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">4Q3000V0000000000</instra:tracking.ecid>
    
    #             <instra:tracking.FlowEventId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">338252766</instra:tracking.FlowEventId>
    
    #             <instra:tracking.FlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">16271650</instra:tracking.FlowId>
    
    #             <instra:tracking.CorrelationFlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OE9SivVDg^T_I9w0yf1ZBm2v0007m9</instra:tracking.CorrelationFlowId>
    
    #             <instra:tracking.quiescing.SCAEntityId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">11365</instra:tracking.quiescing.SCAEntityId>
    
    #          </wsa:ReferenceParameters>
    
    #       </wsa:ReplyTo>
    
    #       <wsa:FaultTo>
    
    #          <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    
    #       </wsa:FaultTo>
    
    #   </env:Header>
    
    #   <env:Body xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    
    #       <UpdateResponse xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:client="http://xmlns.oracle.com/CardServiceApplication/UpdateCardServiceComposite/UpdateCardBpel" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
    
    #          <ns4:MessageResponseHeader>
    
    #             <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0709</ns1:ServiceId>
    
    #             <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ns1:ServiceRequestorId>
    
    #             <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
    
    #             <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1664453774446</ns1:RequestID>
    
    #             <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
    
    #             <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220929</ns1:TimeStamp>
    
    #             <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
    
    #             <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
    
    #          </ns4:MessageResponseHeader>
    
    #          <ns4:MessageResponseBody>
    
    #             <ns4:ResponseDetails>
    
    #               <ns4:SourceCode>DPASYSTEM</ns4:SourceCode>
    
    #               <ns4:AddOverridden/>
    
    #               <ns4:ErrorCode>-1</ns4:ErrorCode>
    
    #               <ns4:ReturnValue>-1</ns4:ReturnValue>
    
    #               <ns4:TransactionRefNumber/>
    
    #               <ns4:ErrorMessage>123-The Card 4568350003581134 has been already replaced</ns4:ErrorMessage>
    
    #             </ns4:ResponseDetails>
    
    #          </ns4:MessageResponseBody>
    
    #       </UpdateResponse>
    
    #   </env:Body>
    
    # </soapenv:Envelope>"""
    
    # slot_card_block_response = """<UpdateResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update" xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:client="http://xmlns.oracle.com/CardServiceApplication/UpdateCardServiceComposite/UpdateCardBpel" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
    
    #          <ns4:MessageResponseHeader>
    
    #             <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0709</ns1:ServiceId>
    
    #             <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ns1:ServiceRequestorId>
    
    #             <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
    
    #             <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1664453774446</ns1:RequestID>
    
    #             <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220929</ns1:TimeStamp>
    
    #             <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
    
    #             <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
    
    #          </ns4:MessageResponseHeader>
    
    #          <ns4:MessageResponseBody>
    
    #             <ns4:ResponseDetails>
    
    #               <ns4:SourceCode>DPASYSTEM</ns4:SourceCode>
    
    #               <ns4:AddOverridden/>
    
    #               <ns4:ReturnValue>0</ns4:ReturnValue>
    
    #               <ns4:TransactionRefNumber>DPA1664453774446</ns4:TransactionRefNumber>
    
    #             </ns4:ResponseDetails>
    
    #          </ns4:MessageResponseBody>
    
    #       </UpdateResponse>"""
    
    
    # slot_card_block_response = """<UpdateResponse xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:client="http://xmlns.oracle.com/CardServiceApplication/UpdateCardServiceComposite/UpdateCardBpel" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns4="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
    #   <MessageResponseHeader>
    #       <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0709</ns1:ServiceId>
    #       <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">COB</ns1:ServiceRequestorId>
    #       <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
    #       <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">COB1000021495</ns1:RequestID>
    #       <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
    #       <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220707</ns1:TimeStamp>
    #       <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
    #       <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
    #   </MessageResponseHeader>
    #   <MessageResponseBody>
    #       <ResponseDetails>
    #          <SourceCode>TBSSYSTEM</SourceCode>
    #          <AddOverridden/>
    #          <ReturnValue>0</ReturnValue>
    #          <TransactionRefNumber>COB1000021495</TransactionRefNumber>
    #       </ResponseDetails>
    #   </MessageResponseBody>
    # </UpdateResponse>
    # """
    temp_response = xml_to_dict(slot_card_replace_response)
    print(temp_response)
    return_value = get_element_from_dict(temp_response, "ReturnValue")
    
    ErrorCode = str(get_element_from_dict(temp_response,"ErrorCode"))
    ErrorMessage = str(get_element_from_dict(temp_response,"ErrorMessage")).lower()
    
    # print("checking loans response....")
    
    if return_value in ["0", "00"]:
        slot_abort = "no"
        req_id = get_element_from_dict(temp_response, "TransactionRefNumber") #temp_response["Envelope"]["Body"]["UpdateResponse"]["MessageResponseBody"]["ResponseDetails"]["TransactionRefNumber"]
    
    elif ErrorCode == "-1" and "card is already under replacement" in ErrorMessage:
        slot_abort = "duplicate_request"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Duplicate Case creation Request")
        
    else:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Submit Replacement card API ReturnValue - {return_value}")
        slot_msg = "Unfortunately, we are unable to process your request.Please try after some time."
        
    #elif "has been already replaced" in get_value_of(temp_response, "ResponseDetails").get("ErrorMessage"):
    #    slot_msg = "The card has been already replaced"
    #    #slot_msg = get_value_of(temp_response, "ErrorMessage") #temp_response["Envelope"]["Body"]["UpdateResponse"]["MessageResponseBody"]["ResponseDetails"]["ErrorMessage"]
    
    #elif "already under replacement" in get_value_of(temp_response, "ResponseDetails").get("ErrorMessage"):
    #    slot_msg = "The card is already under replacement"
        #slot_msg = get_value_of(temp_response, "ErrorMessage")
    
        
    #else:
    #    slot_msg = get_element_from_dict(temp_response, "ErrorMessage") #temp_response["Envelope"]["Body"]["UpdateResponse"]["MessageResponseBody"]["ResponseDetails"]["ErrorMessage"]
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Finance List API Failed")
            # slot_final_log_to_producer = log_stage("Final Response","System Aborted")
        
        
        
    # print("slot acc list =========> ",slot_user_acc_dict)
    # print("slot slot_personal_finance_accounts ===> ", slot_personal_finance_accounts)
    # print("slot_skip_loans_type_input ====> ", slot_skip_loans_type_input)
    
