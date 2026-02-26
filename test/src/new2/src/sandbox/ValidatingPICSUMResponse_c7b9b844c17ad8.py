def run():
    global slot_image_url
    global slot_cards_len
    global slot_final_log_to_producer
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global slot_user_card_dict
    global channel_id
    global channel_id
    
    if str(api_status_code) in ["200", "201"]:
        #print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        #print(f"slot_image_url set: {slot_image_url}")
        slot_cards_len = len(slot_user_card_dict)
        #print("left out cards ===> ", slot_cards_len)
        #slot_final_status = "Success"
        slot_final_log_to_producer = log_stage("Final Response","Goal Completed","Card Statement Successfully Completed")
        slot_abort = "no"
    else:
        slot_abort = "yes"
        #slot_logging_to_producer = log_stage("Final Response","Error in Image Generation Failed")
        #slot_final_status="System Aborted"
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
        
        
        
