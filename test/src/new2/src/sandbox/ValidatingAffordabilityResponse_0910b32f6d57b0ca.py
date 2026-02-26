def run():
    global slot_current_date_inst
    global slot_profitrate_temp
    global slot_abort
    global slot_affordability_link
    global slot_msg
    global slot_affordability_res
    global slot_profitrate
    global slot_abort
    global slot_affordability_link
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    """slot_affordability_res = <env:Envelope
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:wsa="http://www.w3.org/2005/08/addressing">
        <env:Header>
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/SyncTransactionAlert</wsa:Action>
            <wsa:MessageID>urn:b501dbeb-b783-11ed-85a2-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005xSJqUtJdDg^T_I9h8if00Fm2v00010s
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">424998328
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">19948722
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OQOod5hDg^T_I9w0yf1Zxvxb000Gn3
                    </instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10977
                    </instra:tracking.quiescing.SCAEntityId>
                </wsa:ReferenceParameters>
            </wsa:ReplyTo>
            <wsa:FaultTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
            </wsa:FaultTo>
        </env:Header>
        <env:Body>
            <TransactionAlertResponse
                xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java"
                xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert">
                <ns1:MessageResponseBody>
                    <ns1:ReturnCodeDetails>
                        <ns1:StatusCode>S-000</ns1:StatusCode>
                        <ns1:StatusDesc>Success</ns1:StatusDesc>
                        <ns1:PortalLinkURL>https://istatementuat.dib.ae/DepositoryDirect/?ID=CF50012F1AF44B44BF210939CBAFEACCEHIqd</ns1:PortalLinkURL>
                        <ns1:BinaryDataItems/>
                    </ns1:ReturnCodeDetails>
                </ns1:MessageResponseBody>
            </TransactionAlertResponse>
        </env:Body>
    </env:Envelope>
    """
        
        
    import json
    import base64
    from datetime import datetime
    slot_current_date_inst = datetime.now().strftime("%d/%m/%Y")
    response_affordability_link=xml_to_dict(slot_affordability_res)
    slot_profitrate_temp = slot_profitrate + "% pa"
    
    slot_abort = "yes"
    slot_affordability_link = ""
    slot_msg = ""
    if get_value_of(response_affordability_link,"ReturnCodeDetails").get("StatusCode") == "S-000":
        slot_abort = "no"
        slot_affordability_link = get_value_of(response_affordability_link,"PortalLinkURL")
    
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_affordability_link,"ReturnCodeDetails").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Affordability Link API Invalid Response StatusCode - {slot_statuscode}")
        #slot_msg = get_value_of(response_affordability_link,"ErrorDescription")
