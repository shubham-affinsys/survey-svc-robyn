def run():
    global slot_requestID
    global slot_time_stamp
    global slot_user_cif
    global slot_fetch_app_URI
    global slot_hashed_request
    global slot_fetch_app_jwt
    global slot_requestTimeZone
    global slot_client_ip_address
    global slot_fetch_app_user_agent
    global slot_fetch_app_region_id
    global slot_fetch_app_financial_id
    global slot_fetch_app_life_cycle_stage
    global slot_customer_type_core
    global slot_rmn
    global slot_fetch_app_URI
    global slot_requestID
    import json
    from datetime import datetime
    
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    slot_time_stamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")
    print("Calling API")
    
    secretKey = "DPA"
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    
    jwt = jpype.JClass("com.company.JWTCreation")
    
    temp_cif = slot_user_cif
    temp_rmn = slot_rmn.replace("+", "")
    
    if slot_customer_type_core == "ntb":
       temp_cif = ""
    
    
    slot_fetch_app_URI = f'/fetchApplications?customer-id={temp_cif}&mobileNumber={temp_rmn}&financeApplicationId='
    
    
    # slot_fetch_app_URI = json.dumps(uri)
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, slot_fetch_app_URI))
    
    
    audience = get_env_or_default("AUDIENCE","DPA")
    expirationTime = int(get_env_or_default("CRONJOB_EXPIRATION_TIME",5))
    issuer = get_env_or_default("CRONJOB_ISSUER","EI")
    notBeforeMinutesInPast = int(get_env_or_default("NOT_BEFORE_MINUTES_IN_PAST",2))
    channel = get_env_or_default("CRONJOB_CHANNEL","DPA")
    subject = get_env_or_default("SUBJECT","JWTToken")
    
    slot_fetch_app_jwt = str(
       jwt.CreateJWTToken(
       audience,
       expirationTime,
       issuer,
       notBeforeMinutesInPast,
       subject,
       channel,
       slot_requestID,
       privkey,
       )
    )
       
    slot_requestTimeZone = get_env_or_default("REQUEST_TIME_ZONE","UTC/GMT +5:30 hours")
    slot_client_ip_address = get_env_or_default("CLIENT_CRONJOB_IP","5.195.53.180")
    slot_fetch_app_user_agent = get_env_or_default("USER_AGENT","kafka")
    slot_fetch_app_region_id = get_env_or_default("REGION_ID","UAE")
    slot_fetch_app_financial_id = get_env_or_default("FINANCIAL_ID","DIB")
    slot_fetch_app_life_cycle_stage = get_env_or_default("LIFE_CYCLE_STAGE","CONSUMER_REQUEST")
