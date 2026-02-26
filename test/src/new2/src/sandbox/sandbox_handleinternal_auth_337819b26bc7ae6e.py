def run():
    global slot_customer_type_internal
    global slot_customer_type_internal
    global api_status_code
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    global slot_internal_auth_api_response
    slot_customer_type_internal = ""
    if api_status_code == 400 or (
        slot_internal_auth_api_response.get("detail") == "entry not found"
        and slot_internal_auth_api_response.get("alias") == None
    ):
        is_subscribed = False
    
    else:
        slot_customer_type_internal = slot_internal_auth_api_response.get("customer_type","")
    
