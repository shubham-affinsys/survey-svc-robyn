def run():
    global slot_abort
    global slot_contract_link
    global slot_msg
    global slot_contract_completion_res
    global slot_abort
    global slot_contract_link
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    """slot_contract_completion_res =<?xml version="1.0" encoding="UTF-8"?>\n
    <env:Envelope
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:wsa="http://www.w3.org/2005/08/addressing">
        <env:Header>
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/BusinessTransactionService/SyncTransactionAlert</wsa:Action>
            <wsa:MessageID>urn:f327e336-c7ec-11ed-9a43-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005xq^MBTj3Dg^T_I9h8if00233v00000p
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">436555631
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">20537496
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OS4NwkiDg^T_I9w0yf1^5DNf0009AE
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
                        <ns1:PortalLinkURL>https://istatementuat.dib.ae/DepositoryDirect/?ID=EC2EF91D8A9B6547BE8278F724C6151CFVcfd</ns1:PortalLinkURL>
                        <ns1:BinaryDataItems/>
                    </ns1:ReturnCodeDetails>
                </ns1:MessageResponseBody>
            </TransactionAlertResponse>
        </env:Body>
    </env:Envelope>
    """
        
        
    import json
    import base64
    
    response_affordability_link=xml_to_dict(slot_contract_completion_res)
    slot_abort = "yes"
    slot_contract_link = ""
    slot_msg = ""
    if get_value_of(response_affordability_link,"ReturnCodeDetails").get("StatusCode") == "S-000":
        slot_abort = "no"
        slot_contract_link = get_value_of(response_affordability_link,"PortalLinkURL")
    
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_affordability_link,"ReturnCodeDetails").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Contract Completion API Invalid Response StatusCode - {slot_statuscode}")
        #slot_msg = get_value_of(response_affordability_link,"ErrorDescription")
