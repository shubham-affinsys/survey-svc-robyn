def run():
    global slot_abort
    global slot_is_suspended
    global slot_is_subscribed
    global slot_is_valid_customer
    global slot_user_name
    global slot_user_data
    global slot_user_data
    global bb_db_res
    global slot_user_data
    global slot_user_data
    global slot_api_status_code_generic
    global slot_rmn
    global channel_code
    global slot_cust_exists
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global bb_db_res
    global bb_db_res
    import time
    slot_abort = "yes"
    if slot_api_status_code_generic == 400 or (bb_db_res.get("detail") == "entry not found" and bb_db_res.get("alias")==None):
        # no entry exists in bb database
        slot_user_data = {
            "is_subscribed": False,  # to be changed to true after otp validation
            "is_suspended": False,
            "suspended_timestamp": None,
            "rmn": slot_rmn,
            "channel_code": channel_code,
            "tnc_accepted": False, # to be changed to true after tnc is tnc_accepted,
            "push_message_allowed": True,
            "push_message_enabled_timestamp": None,
            "push_message_disabled_timestamp": None
        }
        try:
            slot_user_data['alias'] = channel_provided_name
        except NameError:
            slot_user_data['alias'] = 'User'
    else:
        slot_user_data = bb_db_res
        # entry exists in bb database
    #print("slot_cust_exists",slot_cust_exists)
    slot_user_data['is_valid_customer'] = True if slot_cust_exists == 'yes' else False
    #print(f"User Data: {slot_user_data}")
    if slot_user_data.get("is_suspended"):
        if time.time() > slot_user_data["suspended_timestamp"] + timedelta(hours=24).total_seconds():
            slot_user_data['is_suspended'] = False
    slot_is_suspended = "yes" if slot_user_data.get('is_suspended') else "no"
    slot_is_subscribed = "yes" if slot_user_data.get('is_subscribed') else "no"
    slot_is_valid_customer = "yes" if slot_user_data.get('is_valid_customer') else "no"
    slot_user_name = slot_user_data['alias']
    #print("slot_is_subscribed", slot_is_subscribed)
    #print("slot_is_suspended", slot_is_suspended)
    #print("slot_user_data", slot_user_data)
    
        
