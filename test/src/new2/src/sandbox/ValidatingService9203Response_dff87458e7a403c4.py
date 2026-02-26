def run():
    global slot_abort
    global slot_Bypass_service_9203
    global slot_service_9203_response
    global slot_service_9203_response
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_abort
    global slot_payment_reference_id
    global slot_masked_payment_reference_id
    global slot_statuscode
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_txn_log_to_producer
    global slot_payment_reference_id
    global channel_id
    global channel_id
    global slot_payment_reference_id
    if slot_Bypass_service_9203 != "no":
        slot_service_9203_response = """"""
    
    
    response_dict = replace_nulls(xml_to_dict(slot_service_9203_response))
    response_body = get_value_of(response_dict, "MessageResponseBody")
    
    slot_abort = "yes"
    
    try:
        if "FaultDetails" in response_body:
            slot_statuscode = get_element_from_dict(response_body, "ErrorCode")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Gateway Confirmation API Invalid Response ErrorCode - {slot_statuscode}")
    
        elif "StatusCode" in response_body:
            StatusCode = response_body["StatusCode"]
            StageStatus = response_body["StageStatus"]
            CoreTxnCode = response_body["CoreTxnCode"].replace(" ", "")
    
            if StatusCode == "000" and StageStatus == "COMPLETED" and CoreTxnCode != "":
                slot_abort = "no"
                slot_payment_reference_id = CoreTxnCode
                slot_masked_payment_reference_id = slot_payment_reference_id[:2] + "X"*6 + slot_payment_reference_id[-3:]
            
            elif StatusCode == "000" and StageStatus != "COMPLETED" and CoreTxnCode == "":
                slot_abort = "in_progress"
                slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"Gateway Confirmation Payment Invalid StatusCode & StageStatus -  {StatusCode + ' : ' + StageStatus}")
    
            else:
                slot_abort = "yes"
                slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"Gateway Confirmation Payment Invalid StatusCode & StageStatus -  {StatusCode + ' : ' + StageStatus}")
    
        else:
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Gateway Confirmation API Invalid Response")
    
    except Exception as e:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Gateway Confirmation API Invalid Response")
