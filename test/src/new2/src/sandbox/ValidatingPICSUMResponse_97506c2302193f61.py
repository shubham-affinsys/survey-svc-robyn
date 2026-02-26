def run():
    global slot_image_url
    global slot_abort
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global channel_id
    
    if str(api_status_code) in ["200", "201"]:
        #print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        #print(f"slot_image_url set: {slot_image_url}")
        #slot_final_log_to_producer = log_stage("Final Response","Success")
        #slot_final_status = "Success"
        slot_abort = "no"
        slot_interactive_list_title = "Select Account"
        interactive_list_subtitle = ""
    else:
        slot_abort = "yes"
        #slot_logging_to_producer = log_stage("Final Response","Error in Image Generation Failed")
        #slot_final_status="System Aborted"
        #slot_txn_log_to_producer = log_stage("Final Response","System Aborted")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
    
