def run():
    global slot_image_url
    global slot_abort
    global slot_email
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global slot_iban_letter_note
    global slot_iban_letter_note
    global channel_id
    
    
    if str(api_status_code) in ["200", "201"]:
        #print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        #slot_final_log_to_producer = log_stage("Final Response","Goal Completed",None)
        slot_abort = "no"
        if slot_email:    
            slot_iban_letter_note = "• Please validate all the above fields including email ID\n• Charges will be deducted before letter issuance"
        else:
            slot_iban_letter_note = "• Please validate all the above fields\n• Charges will be deducted before letter issuance"
            
    else:
        slot_abort = "yes"
        #slot_logging_to_producer = log_stage("Final Response","Error in Image Generation Failed")
        #slot_final_status="System Aborted"
        #slot_txn_log_to_producer = log_stage("Final Response","System Aborted")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
    
    
