def run():
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_OutStandingLimit
    global channel_id
    global slot_lowerlimit
    slot_abort = "yes"
    
    # Loweer limit less than credit limit
    if float(str(slot_lowerlimit).replace(" ","").replace(",","")) <= float(slot_OutStandingLimit):
        
        slot_abort = "no"
        pass
    
    # Lower Limit more than credit limit
    else:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Lower Limit Greater Than User Offer Amount")
        pass
