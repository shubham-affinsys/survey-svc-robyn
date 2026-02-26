def run():
    global slot_image_url
    global slot_abort
    global slot_final_log_to_producer
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global channel_id
    global channel_id
    
    if str(api_status_code) in ["200", "201"]:
        # print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        # print(f"slot_image_url set: {slot_image_url}")
        #slot_final_log_to_producer = log_stage("Final Response","Success")
        slot_abort = "no"
        slot_final_log_to_producer = log_stage("Final Response","Goal Completed",None)
    else:
        slot_abort = "yes"
        #slot_final_log_to_producer = log_stage("Final Response","Error in Image Generation Failed")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
