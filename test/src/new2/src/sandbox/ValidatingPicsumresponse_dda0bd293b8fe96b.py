def run():
    global slot_image_url
    global slot_txn_log_to_producer
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global channel_id
    global channel_id
    
    if str(api_status_code) in ["200", "201"]:
        #print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        #print(f"slot_image_url set: {slot_image_url}")
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Declined" + f" :  {slot_sia_initiation_channel}")
        #slot_final_status = "Success"
        slot_abort = "no"
    else:
        slot_abort = "yes"
        #slot_logging_to_producer = log_stage("Final Response","Error in Image Generation Failed")
        #slot_final_status="System Aborted"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Image Generation API Failed" + f" :  {slot_sia_initiation_channel}")
