def run():
    global slot_abort
    global slot_Bypass_af_confirmation
    global slot_af_confirmation_response
    global slot_af_confirmation_response
    global slot_abort
    global slot_txn_log_to_producer
    global channel_id
    if slot_Bypass_af_confirmation == "yes":
        slot_af_confirmation_response = {
                  "Data": {
                    "APIStatus": {
                      "statusCode": "000",
                      "statusMessage": "Success",
                      "appStatusDetails": {
                        "appStatusCode": "000",
                        "appStatusMessage": "Success"
                      }
                    }
                  }
                }
    
    
    slot_abort = "yes"
    
    statusCode = get_element_from_dict(slot_af_confirmation_response, "statusCode")
    
    if statusCode == "000":
        slot_abort = "no"
    else:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Confirmation Service Invalid statusCode - {statusCode} ")
