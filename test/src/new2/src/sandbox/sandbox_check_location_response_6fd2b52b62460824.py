def run():
    global slot_need_api_call
    global slot_need_api_call
    global slot_atm_requestID
    global slot_atm_time_stamp
    global slot_atm_request
    global slot_hashed_request
    global slot_atm_jwt
    global slot_requestTimeZone
    global slot_client_ip_address
    global slot_atm_user_agent
    global slot_atm_region_id
    global slot_atm_financial_id
    global slot_atm_life_cycle_stage
    global slot_atm_request
    global slot_atm_requestID
    
    slot_need_api_call = "yes"
    
    
    
    from cache import cache
    import json
    from datetime import datetime
    location_service_response = cache.get("ATM_BRANCH_LOCATIONS",None)
    
    if location_service_response:
       slot_need_api_call ="no"
       print("Took from cache")
    
    
    else:
    
       slot_atm_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
       slot_atm_time_stamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")
       print("Calling API")
    
       secretKey = "DPA"
       privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    
       jwt = jpype.JClass("com.company.JWTCreation")
    
    
       slot_atm_request = json.dumps("/VirtualizedRestUtilityService/V1/GetLocation?AreaID=-1&emirateID=-1&ServiceID=-1&dtModified=-1")
       slot_hashed_request = str(jwt.calcHmacSha256(secretKey, slot_atm_request))
    
    
       audience = get_env_or_default("AUDIENCE","DPA")
       expirationTime = int(get_env_or_default("CRONJOB_EXPIRATION_TIME",5))
       issuer = get_env_or_default("CRONJOB_ISSUER","EI")
       notBeforeMinutesInPast = int(get_env_or_default("NOT_BEFORE_MINUTES_IN_PAST",2))
       channel = get_env_or_default("CRONJOB_CHANNEL","DPA")
       subject = get_env_or_default("SUBJECT","JWTToken")
    
       slot_atm_jwt = str(
          jwt.CreateJWTToken(
          audience,
          expirationTime,
          issuer,
          notBeforeMinutesInPast,
          subject,
          channel,
          slot_atm_requestID,
          privkey,
          )
       )
          
       slot_requestTimeZone = get_env_or_default("REQUEST_TIME_ZONE","UTC/GMT +5:30 hours")
       slot_client_ip_address = get_env_or_default("CLIENT_CRONJOB_IP","5.195.53.180")
       slot_atm_user_agent = get_env_or_default("USER_AGENT","kafka")
       slot_atm_region_id = get_env_or_default("REGION_ID","UAE")
       slot_atm_financial_id = get_env_or_default("FINANCIAL_ID","DIB")
       slot_atm_life_cycle_stage = get_env_or_default("LIFE_CYCLE_STAGE","CONSUMER_REQUEST")
    
    
    
    
