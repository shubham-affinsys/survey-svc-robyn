def run():
    global slot_Bypass_af_review
    global slot_Bypass_efr_in_froms
    global slot_Bypass_avg_affordability_in_froms
    global slot_Bypass_min_affordability_in_froms
    global slot_Bypass_dedup
    global slot_Bypass_af_confirmation
    global slot_Bypass_fetch_application
    global slot_Bypass_service_6329
    global slot_Bypass_service_2992
    global slot_Bypass_service_0332
    global slot_Bypass_service_9516
    global slot_Bypass_service_9220
    global slot_Bypass_service_9203
    global slot_ll_customer_type
    global slot_acc_iban_number
    global slot_acc_type
    global slot_CustomerSegment
    global slot_disable_af_flow
    slot_Bypass_af_review = "no"
    slot_Bypass_efr_in_froms = "no"
    slot_Bypass_avg_affordability_in_froms = "no"
    slot_Bypass_min_affordability_in_froms = "no"
    slot_Bypass_dedup = "no"
    slot_Bypass_af_confirmation = "no"
    slot_Bypass_fetch_application = "no"
    slot_Bypass_service_6329 = "no"
    slot_Bypass_service_2992 = "no"
    slot_Bypass_service_0332 = "no"
    slot_Bypass_service_9516 = "no"
    slot_Bypass_service_9220 = "no"
    slot_Bypass_service_9203 = "no"
    
    
    # initializing slots as blank, these will be set during journey
    slot_ll_customer_type = ""
    slot_acc_iban_number = ""
    slot_acc_type = ""
    slot_CustomerSegment = ""
    
    slot_disable_af_flow = get_env_or_default("DISABLE_AF_JOURNEY", "yes")
