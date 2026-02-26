def run():
    global slot_final_status
    global slot_abort
    global slot_is_subscribed
    global slot_api_status_code_generic
    global api_status_code
    global api_status_code
    global bb_db_res
    global bb_db_res
    global bb_db_res
    global bb_db_res
    import time
    slot_final_status = None
    slot_abort = "yes"
    if api_status_code == 400 or (bb_db_res.get("detail") == "entry not found" and bb_db_res.get("alias")==None):
        is_subscribed = False
    else:
        if bb_db_res.get('is_subscribed'):
            is_subscribed = bb_db_res['is_subscribed']
        else:
            is_subscribed = False
    slot_is_subscribed = "yes" if is_subscribed else "no"
    
    slot_api_status_code_generic = api_status_code
