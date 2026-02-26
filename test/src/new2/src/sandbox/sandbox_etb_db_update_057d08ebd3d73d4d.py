def run():
    global slot_user_data
    global slot_user_data
    global slot_internal_auth_api_response
    global slot_user_data
    global slot_inactivity_user_preference
    
    from datetime import datetime
    import json
    
    current_timestamp = datetime.now().timestamp()
    slot_user_data = slot_internal_auth_api_response | {
            "customer_type":"etb",
            "last_session_start_timestamp":current_timestamp,
            "inactivity_user_preference":slot_inactivity_user_preference,
            "is_logged_out":False
        }
    
    slot_user_data = json.dumps(slot_user_data)
    
    
    # Commit Nov 12
