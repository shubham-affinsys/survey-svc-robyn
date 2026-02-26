def run():
    global slot_abort
    global slot_abort
    global slot_link
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    global slot_face_validate_res
    global slot_face_validate_res
    global slot_face_validate_res
    #slot_link = "https://istatementuat.dib.ae/Dtech.EFR.POC/?id=Zg1VKoxiXs5EqlgfGeUhAQ=="
    
    import json
    #slot_face_validate_res = json.loads(slot_face_validate_res)
    slot_abort = "yes"
    if slot_face_validate_res.get("APIStatus").get("statusCode") == "S-000":
        slot_abort = "no"
        slot_link = slot_face_validate_res.get("Data").get("validateResultURL")
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(slot_face_validate_res.get("APIStatus").get("statusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Face-validate link API Invalid Response statusCode - {slot_statuscode}")
        # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Face-validate link API Invalid Response")
    
