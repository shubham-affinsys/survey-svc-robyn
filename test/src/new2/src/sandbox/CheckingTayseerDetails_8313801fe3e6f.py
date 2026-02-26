def run():
    global slot_abort
    global slot_get_tayseer_response
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_final_charges_for_advance
    global channel_id
    #print(f"Tayseer Charges ---> {slot_get_tayseer_response}")
    # slot_get_tayseer_response = """<?xml version="1.0" encoding="UTF-8"?>\n
    # <env:Envelope
    #   xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    #   xmlns:wsa="http://www.w3.org/2005/08/addressing">
    #   <env:Header>
    #     <wsa:MessageID>urn:CC271EE0A10F11ECBFCF9527B33B82EF</wsa:MessageID>
    #     <wsa:ReplyTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Fw6000pl100000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:49:34.644+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:ReplyTo>
    #     <wsa:FaultTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Fw6000pl100000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:49:34.644+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:FaultTo>
    #   </env:Header>
    #   <env:Body>
    #     <UpdateAccountResponse
    #       xmlns:ns51="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/UpdateAccount"
    #       xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/UpdateAccount">
    #       <ns52:MessageHeader
    #         xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    #         <ns52:ServiceId>0339</ns52:ServiceId>
    #         <ns52:ServiceRequestorId>DPA</ns52:ServiceRequestorId>
    #         <ns52:ServiceProviderId>IBM</ns52:ServiceProviderId>
    #         <ns52:RequestID>1646984974178646</ns52:RequestID>
    #         <ns52:TimeStamp>20220311</ns52:TimeStamp>
    #         <ns52:RequestLifeCycleStage>RESP</ns52:RequestLifeCycleStage>
    #         <ns52:MessageStatus>Y</ns52:MessageStatus>
    #       </ns52:MessageHeader>
    #       <ns51:MessageResponseBody>
    #         <ns51:TransactionInformation>
    #           <ns51:TransactionReference>DAP1646984974178</ns51:TransactionReference>
    #           <ns51:TransactionFlag>S</ns51:TransactionFlag>
    #           <ns51:AccountNumber>030520019006801</ns51:AccountNumber>
    #           <ns51:CommissionCharge>309.75</ns51:CommissionCharge>
    #           <ns51:TayseerAmount>1000</ns51:TayseerAmount>
    #         </ns51:TransactionInformation>
    #       </ns51:MessageResponseBody>
    #     </UpdateAccountResponse>
    #   </env:Body>
    # </env:Envelope>"""
    temp_details = remove_namespace(slot_get_tayseer_response)
    charges_details = temp_details["Envelope"]["Body"]["TayseerChargesInfoResponse"]
    slot_abort = "no"
    if "FaultDetails" in charges_details:
        slot_msg = charges_details["FaultDetails"]["ErrorDescription"]
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","ayseer Charge API Failed")
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Tayseer Charge API Failed")
        #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
    else:
        #print("got charges...")
        slot_final_charges_for_advance = charges_details["MessageResponseBody"]["CommissionCharge"] if charges_details["MessageResponseBody"]["CommissionCharge"] else "0"
        #print(f"Charges Amount.. {slot_final_charges_for_advance}")
