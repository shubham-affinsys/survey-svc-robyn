def run():
    global slot_2409_response
    global slot_approved_reference_num
    global slot_submitted_reference_num
    global slot_submission_text
    global slot_abort
    global slot_bypass_2409
    global slot_2409_response
    global slot_2409_response
    global slot_2409_response
    global slot_txn_log_to_producer
    global slot_abort
    global slot_a_dict
    global slot_s_dict
    global slot_a_dict
    global slot_s_dict
    global slot_approved_finances
    global slot_submitted_finances
    global slot_logging_text
    global slot_approved_finances
    global slot_submitted_finances
    global slot_logging_text
    global channel_id
    global slot_2409_response
    global slot_a_dict
    global slot_s_dict
    global slot_a_dict
    global slot_s_dict
    global slot_logging_text
    global slot_txn_log_to_producer
    global slot_submitted_finances
    global slot_submission_text
    global slot_abort
    global slot_txn_log_to_producer
    global slot_submitted_reference_num
    global slot_approved_finances
    global slot_submitted_finances
    global slot_approved_finances
    global slot_logging_text
    global slot_submission_text
    global channel_id
    global slot_user_acc_dict
    global slot_approved_reference_num
    global slot_requestID
    global slot_user_acc_dict
    global slot_submitted_finances
    global slot_logging_text
    global slot_logging_text
    global slot_s_dict
    global slot_a_dict
    global slot_s_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_s_dict
    global slot_user_acc_dict
    if slot_bypass_2409 == "yes":
        slot_2409_response = {
          "Data": {
            "customerInformation": {
              "cif": "1022047"
            },
            "financeInformation": [
              {
                "contractReferenceNumber": "997MO41251260012",
                "userReferenceNumber": "81005216",
                "stageInformation": {
                  "stage": "RAO"
                }
              },
              {
                "contractReferenceNumber": "997MO41251280001",
                "userReferenceNumber": "81005217",
                "stageInformation": {
                  "stage": "RAO"
                }
              },
              {
                "contractReferenceNumber": "001MO67253450002",
                "userReferenceNumber": "81005218",
                "stageInformation": {
                  "stage": "Finish"
                }
              }
            ]
          },
          "APIStatus": {
            "statusType": "FUNCTIONAL",
            "identifier": "application.Finance.CreateEMIDeferralServiceAPI",
            "statusCode": "000",
            "statusMessage": "SUCCESS",
            "statusDescription": "Success",
            "appStatusDetails": [
              {
                "appStatusCode": "000",
                "appStatusMessage": "SUCCESS",
                "appStatusDescription": "SUCCESS"
              }
            ]
          }
        }
    
    slot_2409_response = replace_nulls(slot_2409_response)
    
    api_status = get_element_from_dict(slot_2409_response, "APIStatus")
    statusCode = get_element_from_dict(api_status, "statusCode")
    
    slot_approved_reference_num = ""
    slot_submitted_reference_num = ""
    slot_submission_text = ""
    
    slot_abort = "yes"
    
    if statusCode == "000":
    
        try:
            slot_abort = "no"
            financeInformation = get_element_from_dict(slot_2409_response, "financeInformation")
    
            for item in financeInformation:
                ref_number = get_element_from_dict(item, "userReferenceNumber")
                slot_user_acc_dict[item["contractReferenceNumber"]]["reference_num"] = ref_number
                if get_element_from_dict(item, "stage") == "RAO":
                    slot_user_acc_dict[item["contractReferenceNumber"]]["approval_type"] = "S"
                    slot_submitted_reference_num = ref_number
                elif get_element_from_dict(item, "stage").lower() == "finish":
                    slot_user_acc_dict[item["contractReferenceNumber"]]["approval_type"] = "A"
                    slot_approved_reference_num = slot_requestID
    
            logger.debug(f"slot_user_acc_dict --> {slot_user_acc_dict}")
    
            slot_a_dict = {}
            slot_s_dict = {}
    
            slot_a_dict = {k: v for k, v in slot_user_acc_dict.items() if v["approval_type"] == "A"}
            slot_s_dict = {k: v for k, v in slot_user_acc_dict.items() if v["approval_type"] == "S"}
    
            slot_approved_finances = "yes" if slot_a_dict else "no"
            slot_submitted_finances = "yes" if slot_s_dict else "no"
    
            slot_logging_text = ""
    
            slot_approved_finances = "yes" if slot_a_dict else "no"
            slot_submitted_finances = "yes" if slot_s_dict else "no"
    
            if slot_approved_finances == "yes" and slot_submitted_finances == "yes":
                slot_logging_text = "Approved & Submitted"
            elif slot_approved_finances == "yes":
                slot_logging_text = "Approved"
            elif slot_submitted_finances == "yes":
                slot_logging_text = "Submitted"
    
            if slot_logging_text:
                slot_txn_log_to_producer = log_stage("Final Response","Goal Completed","EMI Deferment Request - " + slot_logging_text)
    
            if slot_submitted_finances == "yes":
                slot_submission_text = " is \n" if len(slot_s_dict) == 1 else " are \n"
                for finance,details in slot_s_dict.items():
                    print(finance, details)
                    slot_submission_text += "\n" + finance + " - " + details["reference_num"]
    
            logger.debug(f"slot_a_dict ==> {slot_a_dict}")
            logger.debug(f"slot_s_dict ==> {slot_s_dict}")
    
        except Exception as e:
            slot_abort = "yes"
            logger.error("Exception while parsing Create EMI deferment response : ", e)
            slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"EMI Deferment Creation API Invalid Response")
    
    else:
        slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"EMI Deferment Creation API Invalid Status Code - {statusCode}")
