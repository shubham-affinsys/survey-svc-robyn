def run():
    global slot_pattern_flag
    global slot_reinput
    global slot_pattern_flag
    global slot_pattern_flag
    global slot_user_credit_limit
    global slot_user_credit_limit_temp
    global slot_user_credit_limit_temp
    global slot_upperlimit_temp
    global slot_upperlimit_temp
    global slot_lowerlimit_temp
    global slot_lowerlimit_temp
    global slot_reinput
    global slot_user_credit_limit_temp
    global slot_upperlimit_temp
    global slot_lowerlimit_temp
    global slot_reinput
    global slot_user_credit_limit
    global slot_reinput
    global slot_reinput
    global slot_user_credit_limit
    global slot_reinput
    global slot_user_credit_limit
    global slot_user_credit_limit
    global slot_OutStandingLimit
    global slot_lowerlimit
    global slot_user_credit_limit_temp
    global slot_user_credit_limit_temp
    global slot_upperlimit_temp
    global slot_user_credit_limit_temp
    global slot_lowerlimit_temp
    global slot_user_credit_limit_temp
    global slot_lowerlimit_temp
    global slot_reinput
    global slot_user_credit_limit_temp
    global slot_user_credit_limit_temp
    global slot_upperlimit_temp
    global slot_reinput
    global slot_reinput
    slot_pattern_flag = True
    slot_reinput = "no"
    
    credit_limit = slot_user_credit_limit.lower().strip(" ")
    print("credit_limit initial input ==>",credit_limit)
    
    # if credit_limit.startswith("aed"):
    #     credit_limit = credit_limit.replace("aed", "")
    #     credit_limit = credit_limit.replace(",","")
            
    #     if not is_float(credit_limit):
    #         slot_pattern_flag = False
                    
    # elif is_float(credit_limit.replace(",","")):
    #     credit_limit = credit_limit.replace(",","")
    if validate_only_integers(credit_limit):
        pass   
    else:
        slot_pattern_flag = False
    
    if slot_pattern_flag:
        
        slot_user_credit_limit = get_amount(credit_limit)
        slot_user_credit_limit_temp = str(slot_user_credit_limit).replace(",","")
        slot_user_credit_limit_temp = float(slot_user_credit_limit_temp)
        
        slot_upperlimit_temp = str(slot_OutStandingLimit).replace(",","")
        slot_upperlimit_temp = float(slot_upperlimit_temp)
        
        slot_lowerlimit_temp = str(slot_lowerlimit).replace(",","")
        slot_lowerlimit_temp = float(slot_lowerlimit_temp)
        if not slot_user_credit_limit_temp % 500 ==0:
            slot_reinput ="amt_inv"
            
        elif slot_user_credit_limit_temp <= slot_upperlimit_temp and slot_user_credit_limit_temp >= slot_lowerlimit_temp and slot_user_credit_limit_temp % 500 ==0:
            slot_reinput = "no"
            
        elif slot_user_credit_limit_temp < slot_lowerlimit_temp:
            slot_reinput = "min_amt"
            
        elif slot_user_credit_limit_temp > slot_upperlimit_temp:
            slot_reinput = "max_amt"
            
        else:
            slot_reinput = "invalid_amount"
            
    
        if slot_user_credit_limit != "not valid":
            
            if slot_user_credit_limit == "0":
                slot_reinput = "invalid_amount"
                
        else:
            slot_reinput = "invalid_amount"
    
    else:
        slot_reinput = "invalid_amount"
        
    # print("slot_payment_amount_choice_temp ===>",slot_user_credit_limit_temp)
    # print("type of slot_payment_amount_choice_temp ===>",type(slot_user_credit_limit_temp))
    # print("slot_upperlimit_temp ===>",slot_upperlimit_temp)
    # print("type of slot_upperlimit_temp ===>",type(slot_upperlimit_temp))
    # print("slot_lowerlimit_temp ===>",slot_lowerlimit_temp)
    # print("type of slot_lowerlimit_temp ===>",type(slot_lowerlimit_temp))
    
    
    
    
    
    
    
    
    
    
    
    
    
