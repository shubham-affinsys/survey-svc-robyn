def run():
    global slot_is_success
    global slot_optin_optput_response
    global slot_msg
    global slot_optin_choice
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_is_success
    global slot_final_log_to_producer
    global slot_msg
    global channel_id
    global channel_id
    global channel_id
    global slot_optin_choice
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global slot_optin_choice
    global channel_id
    global channel_id
    # print("after optin submission...........")
    # print(f"slot_optin_optput_response ===> {slot_optin_optput_response}")
    
    temp_details = remove_namespace(slot_optin_optput_response)
    slot_is_success = "false"
    api_response = temp_details["Envelope"]["Body"]["UpdateOptinOptoutResponse"]
    if "FaultDetails" in api_response:
        # print("failed to update optin-optout status...")
        slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        if slot_optin_choice == "optin":
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optin Update API Failed")
            #slot_final_log_to_producer = log_stage("Final Response","Optin Update API Failed")
        else:
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optout Update API Failed")
            #slot_final_log_to_producer = log_stage("Final Response","Optout Update API Failed")
    else:
        details = api_response["MessageResponseBody"]
        # print(f"details ====> {details}")
        if details["isSuccess"] == "true":
            # print("optin optout updated succesfully....")
            slot_is_success = "true"
            #slot_final_status = "Success"
            #slot_final_log_to_producer = log_stage("Final Response","Success")
            slot_final_log_to_producer = log_stage("Final Response","Goal Completed",None)
        else:
            # print("failed to update...")
            user_choice = "Opt In" if slot_optin_choice == "optin" else "Opt Out"
            slot_msg = f"Oops! failed to update {user_choice}. Please try after some time."
            if slot_optin_choice == "optin":
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optin Update API Failed")
                #slot_final_log_to_producer = log_stage("Final Response","Optin Update API Failed")
            else:
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Optout Update API Failed")
                #slot_final_log_to_producer = log_stage("Final Response","Optout Update API Failed")
