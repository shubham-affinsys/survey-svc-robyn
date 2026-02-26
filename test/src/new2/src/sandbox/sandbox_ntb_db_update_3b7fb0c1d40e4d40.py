def run():
    global slot_user_data
    global slot_name
    global slot_user_name
    global slot_name
    global slot_user_data
    global slot_rmn
    global channel_code
    global slot_inactivity_user_preference
    global slot_user_data
    global slot_user_data
    global slot_name
    global slot_user_data
    from datetime import datetime
    import json
    
    current_timestamp = datetime.now().timestamp()
    slot_user_data = {
            "is_subscribed": True,  # to be changed to true after otp validation
            "is_suspended": False,
            "is_valid_customer":False,
            "suspended_timestamp": None,
            "rmn": slot_rmn,
            "channel_code": channel_code,
            "tnc_accepted": True, # to be changed to true after tnc is tnc_accepted,
            "push_message_allowed": True,
            "push_message_enabled_timestamp": None,
            "push_message_disabled_timestamp": None,
            "customer_type":"ntb",
            "last_session_start_timestamp":current_timestamp,
            "last_updated":current_timestamp,
            "inactivity_user_preference":slot_inactivity_user_preference,
            "is_logged_out":False
        }
    slot_name = slot_name.title()
    slot_user_name = slot_user_data['alias'] = slot_name
    try:
        del slot_user_data["detail"]
    except:
        pass
    
    slot_user_data = json.dumps(slot_user_data)
    
    
    
