def run():
    global slot_bypass_submit_iban_letter
    global slot_abort
    global slot_submit_iban_letter_response
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_submit_iban_letter_response
    global channel_id
    if slot_bypass_submit_iban_letter:
        slot_submit_iban_letter_response = """<TransactionAlertResponse xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert">
       <ns1:MessageResponseBody>
          <ns1:ReturnCodeDetails>
             <ns1:StatusCode>S-000</ns1:StatusCode>
             <ns1:StatusDesc>Success</ns1:StatusDesc>
             <ns1:BinaryDataItems/>
          </ns1:ReturnCodeDetails>
       </ns1:MessageResponseBody>
    </TransactionAlertResponse>"""
    
    
    
    slot_abort = "yes"
    
    
    submit_enr_response = replace_nulls(xml_to_dict(slot_submit_iban_letter_response))
    
    
    if (status_code := str(get_value_of(submit_enr_response, "StatusCode"))) == "S-000":
       slot_abort = "no"
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Submit Account Confirmation Letter API Status Code {status_code}",
        )
    
