def run():
    global slot_abort
    global slot_Passport_ExpireDatef
    global slot_NationIdExpiryDatef
    global slot_Passport_ExpireDate
    global slot_NationIdExpiryDate
    global slot_txn_log_to_producer
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_Passport_ExpireDatef
    global slot_NationIdExpiryDatef
    global channel_id
    global channel_id
    
    from datetime import datetime
    slot_abort = "yes"
    
    
    # Try parsing Date Time
    try:
        
        slot_Passport_ExpireDatef = datetime.strptime(slot_Passport_ExpireDate,"%Y%m%d")
        slot_NationIdExpiryDatef = datetime.strptime(slot_NationIdExpiryDate,"%d-%b-%Y")
        
        # Documents Expired
        if slot_Passport_ExpireDatef< datetime.today() or slot_NationIdExpiryDatef< datetime.today():
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","KYC Expired" + f" :  {slot_sia_initiation_channel}")
            pass
        
        # Documents ARE VALID
        else:
            slot_abort = "no"
            
    # Datetime in wrong format
    except Exception as e:
        slot_abort = "error"
        slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Customer Information API Invalid Response" + f" :  {slot_sia_initiation_channel}")
        pass
