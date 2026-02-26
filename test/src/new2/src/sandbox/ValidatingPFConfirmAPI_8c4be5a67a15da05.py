def run():
    global slot_abort
    global slot_msg
    global slot_contract_confirmation_response
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    
    import json
    import base64
    response_confirm_ser=xml_to_dict(slot_contract_confirmation_response)
    slot_abort = "yes"
    slot_msg = ""
    if get_value_of(response_confirm_ser,"MessageResponseBody").get("StatusCode") == "GTW00000000":
        slot_abort = "no"
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF Confirm API Invalid Response")
