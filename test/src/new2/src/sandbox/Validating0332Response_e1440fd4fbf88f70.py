def run():
    global slot_abort
    global slot_payment_reference_id
    global slot_Bypass_service_0332
    global slot_service_0332_response
    global slot_service_0332_response
    global slot_statuscode
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_payment_reference_id
    global slot_masked_payment_reference_id
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    global slot_payment_reference_id
    global slot_payment_reference_id
    if slot_Bypass_service_0332 != "no":
        slot_service_0332_response = """<env:Envelope xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:wsa="http://www.w3.org/2005/08/addressing">
           <env:Header>
              <wsa:Action>http://xmlns.soa.dib.ae/wsdl/UtilityService/generateAccEntries</wsa:Action>
              <wsa:MessageID>urn:913aa7ad-4323-11ed-affe-0021f68ea719121</wsa:MessageID>
              <wsa:ReplyTo>
                 <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                 <wsa:ReferenceParameters>
                    <instra:tracking.ecid xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005uY6zDUT6Dg^T_I9k3yf000SYH000ol4121</instra:tracking.ecid>
                    <instra:tracking.FlowEventId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">XXXXXXXXXXXX</instra:tracking.FlowEventId>
                    <instra:tracking.FlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">XXXXXXXXXX</instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OEU9C4WDg^T_I9w0yf1ZBm2v000EvV121</instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">17392</instra:tracking.quiescing.SCAEntityId>
                 </wsa:ReferenceParameters>
              </wsa:ReplyTo>
              <wsa:FaultTo>
                 <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
              </wsa:FaultTo>
           </env:Header>
           <env:Body>
              <GenerateAccEntriesResponse xmlns:ns53="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountEntry" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:plnk="http://schemas.xmlsoap.org/ws/2003/05/partner-link/" xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/GenerateAccEntriesServiceComposite/GenerateAccEntriesBpel" xmlns:ns51="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Account/GenerateAccEntries" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Account/GenerateAccEntries">
                 <ns52:MessageHeader xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                    <ns52:ServiceId>0332</ns52:ServiceId>
                    <ns52:ServiceRequestorId>FTS</ns52:ServiceRequestorId>
                    <ns52:ServiceProviderId>IBM</ns52:ServiceProviderId>
                    <ns52:RequestID>XXXXXXXXXXXXXXXXXX</ns52:RequestID>
                    <ns52:TimeStamp>20221003</ns52:TimeStamp>
                    <ns52:RequestLifeCycleStage>RESP</ns52:RequestLifeCycleStage>
                    <ns52:MessageStatus>Y</ns52:MessageStatus>
                 </ns52:MessageHeader>
                 <ns51:MessageResponseBody>
                    <ns51:XRef>XXXXXXXXXXXXXXXXXX</ns51:XRef>
                    <ns51:UpBranch>000</ns51:UpBranch>
                    <ns51:BatchNumber>000e</ns51:BatchNumber>
                    <ns51:NumericEntity>2</ns51:NumericEntity>
                    <ns51:DebitTotal>555.55</ns51:DebitTotal>
                    <ns51:CreditTotal>555.55</ns51:CreditTotal>
                    <ns62:TransferInformation xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/TransferInformation">
                       <ns62:Balance>Y</ns62:Balance>
                    </ns62:TransferInformation>
                 </ns51:MessageResponseBody>
              </GenerateAccEntriesResponse>
           </env:Body>
        </env:Envelope>"""
    
    
    response_dict = xml_to_dict(slot_service_0332_response)
    
    slot_abort = "yes"
    slot_payment_reference_id = ""
    response_body = get_value_of(response_dict, "GenerateAccEntriesResponse")
    
    if "FaultDetails" in response_body:
        slot_statuscode = get_element_from_dict(response_body, "ErrorCode")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"ETB Margin Money Payment API Invalid Response ErrorCode - {slot_statuscode}")
    
    else:
        if "BatchNumber" in response_body["MessageResponseBody"]:
            slot_abort = "no"
            slot_payment_reference_id = response_body["MessageResponseBody"]["BatchNumber"]
            slot_masked_payment_reference_id = slot_payment_reference_id[:2] + "X"*6 + slot_payment_reference_id[-3:]
    
        else:
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"ETB Margin Money Payment API Invalid Response")
