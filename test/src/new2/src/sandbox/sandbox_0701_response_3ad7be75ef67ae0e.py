def run():
    global slot_abort
    global slot_msg
    global slot_row
    global slot_user_card_dict
    global slot_0701_ReturnValue
    global slot_card_list_response
    global slot_0701_ReturnValue
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_0701_ReturnValue
    import json
    import base64
    response_dict_card=xml_to_dict(slot_card_list_response)
    #print(json.dumps(response_dict_card, indent=4))
    slot_abort = "no"
    slot_msg = ""
    slot_row = []
    slot_user_card_dict = {}
    slot_0701_ReturnValue = get_value_of(response_dict_card, "MessageResponseBody").get("ResponseDetails").get("ReturnValue")
    if slot_0701_ReturnValue not in ["0", "-1"]:   
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"0701 Invalid Response ReturnValue - {slot_0701_ReturnValue}")
        
