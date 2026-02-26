def run():
    global slot_consider_user_inactivity_preference
    global slot_inactivity_crossed
    global slot_customer_type_internal
    global slot_bypass_internal_data_view
    global slot_is_suspended
    global slot_is_subscribed
    global slot_user_name
    global slot_inactivity_user_preference
    global api_status_code
    global slot_internal_auth_api_response
    global slot_is_suspended
    global slot_is_subscribed
    global slot_inactivity_user_preference
    global api_status_code
    global slot_is_subscribed
    global slot_user_name
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_customer_type_internal
    global slot_customer_type_internal
    global slot_is_logged_out
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_is_logged_out
    global slot_customer_type_internal
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_inactivity_crossed
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_is_logged_out
    
    import time
    from datetime import datetime, timedelta
    
    # Commit nov 28
    consider_user_inactivity_preference = get_env_or_default("CONSIDER_USER_INACTIVITY_PREFERENCE",True)
    slot_consider_user_inactivity_preference = "yes" if consider_user_inactivity_preference else "no"
    
    slot_inactivity_crossed = "yes"
    slot_customer_type_internal = "unregistered"
    if slot_bypass_internal_data_view:
        api_status_code = 200
        slot_internal_auth_api_response = {
        "alias": "Bhuvanesh",
        "is_subscribed": True,
        "tnc_accepted": True,
        "is_valid_customer": True,
        "is_suspended": False,
        # "customer_type": "",
        # "customer_type":"ntb",
        # "customer_type":"etb",
        "last_session_start_timestamp":1693476961.838279,
        # "last_updated":1695619799.9945774
        "customer_type":"etb",
        "last_session_start_timestamp":1693476961.838279,
        "last_updated":1693476961.838279,
        "inactivity_user_preference":"opt_out"
        }
    
    slot_is_suspended = "unregistered"
    slot_is_subscribed = "unregistered"
    slot_user_name = ""
    slot_inactivity_user_preference = ""
        
    # If record does not exist,the customer type is left to default --> unregistered
    if api_status_code == 400 or (
        slot_internal_auth_api_response.get("detail") == "entry not found"
        and slot_internal_auth_api_response.get("alias") == None
    ):
        is_subscribed = False
    
    
    # If record exists
    else:
        
        
        if slot_internal_auth_api_response.get("is_suspended"):
            suspended_time_stamp = slot_internal_auth_api_response["suspended_timestamp"] if slot_internal_auth_api_response["suspended_timestamp"] else 0
            if time.time() > suspended_time_stamp + timedelta(hours=get_env_or_default("SUSPENDED_DURATION", 24)).total_seconds():
                slot_internal_auth_api_response['is_suspended'] = False
        
        slot_is_suspended = "yes" if slot_internal_auth_api_response.get('is_suspended') else "no"
        slot_is_subscribed = "yes" if slot_internal_auth_api_response.get('is_subscribed') else "no"
        slot_inactivity_user_preference = slot_internal_auth_api_response.get("inactivity_user_preference","")
        if slot_is_subscribed == "yes":
            slot_user_name = slot_internal_auth_api_response.get("alias","")
            # No ETB or NTB flag
            if not slot_internal_auth_api_response.get("customer_type"):
                slot_customer_type_internal = "olduser"
    
    
            else:
                slot_customer_type_internal = slot_internal_auth_api_response.get("customer_type")
                slot_is_logged_out = slot_internal_auth_api_response.get("is_logged_out",True)
                print("slot_is_logged_out :",slot_is_logged_out)
                if slot_customer_type_internal == "etb":
                    last_session_start_timestamp = datetime.fromtimestamp(
                        slot_internal_auth_api_response["last_session_start_timestamp"]
                    )
                    print("last_session_start_timestamp :",slot_internal_auth_api_response["last_session_start_timestamp"])
                    if (not slot_is_logged_out) and (
                        datetime.now()
                        <= last_session_start_timestamp
                        + timedelta(days=get_env_or_default("LOGIN_INVALID_DURATION_DAYS", 0.0208))
                    ):
                        slot_inactivity_crossed = "no"
    
    
        # User is unssubscribed. Treat him as unregistered
        else:
            pass
    
    
