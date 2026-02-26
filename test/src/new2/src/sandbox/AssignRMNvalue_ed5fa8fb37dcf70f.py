def run():
    global slot_rmn
    global slot_rmn_contry_code
    global slot_rmn_contry_code
    global channel_id
    global slot_rmn
    global channel_id
    global slot_rmn_contry_code
    global slot_rmn
    global ENV_HARDCODE_UAE_MOBILE_NUMBER
    _ENV_HARDCODE_UAE_MOBILE_NUMBER = get_env_or_default('ENV_HARDCODE_UAE_MOBILE_NUMBER', "no")
    if _ENV_HARDCODE_UAE_MOBILE_NUMBER.lower() == "yes":
        slot_rmn = "0507704377"
        slot_rmn_contry_code = "971507704377"
    else:
        slot_rmn_contry_code = channel_id
        slot_rmn = channel_id[3:]
        
    
    print(f"slot_rmn_contry_code ---> {slot_rmn_contry_code}")    
    print(f" slot_rmn ---> {slot_rmn}")
