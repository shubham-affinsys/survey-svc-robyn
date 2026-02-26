def run():
    global slot_pattern_flag
    global slot_reinput
    global payment_amount_choice
    global slot_pattern_flag
    global slot_min_amount_limit_temp_val
    global slot_min_amount_limit
    global payment_amount_choice
    global payment_amount_choice
    global slot_pattern_flag
    global slot_payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_min_amount_limit_t
    global slot_min_amount_limit_t
    global slot_max_amt_t
    global slot_max_amt_t
    global slot_reinput
    global payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_min_amount_limit_t
    global slot_max_amt
    global slot_reinput
    global slot_payment_amount_choice
    global slot_reinput
    global slot_payment_amount_choice_temp
    global slot_max_amt_t
    global slot_payment_amount_choice_temp
    global slot_min_amount_limit_t
    global slot_payment_amount_choice_temp
    global slot_min_amount_limit_t
    global slot_reinput
    global slot_payment_amount_choice
    global slot_reinput
    global payment_amount_choice
    global slot_payment_amount_choice
    global slot_min_amount_limit
    global slot_max_amt
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_max_amt_t
    global slot_reinput
    global slot_reinput
    global slot_reinput
    global slot_payment_amount_choice_temp
    slot_pattern_flag = True
    slot_reinput = "no"
    payment_amount_choice = payment_amount_choice.lower().strip(" ")
    print("payment_amount_choice initial input ==>",payment_amount_choice)
    # if payment_amount_choice.startswith("aed"):
    #     payment_amount_choice = payment_amount_choice.replace("aed", "")
    #     payment_amount_choice = payment_amount_choice.replace(",","")
    #     slot_min_amount_limit_t = str(slot_min_amount_limit).replace(",","")
    #     slot_min_amount_limit_t = float(slot_min_amount_limit_t)
    #     slot_max_amt_t = str(slot_max_amt).replace(",","")
    #     slot_max_amt_t = float(slot_max_amt)    
    #     if not is_float(payment_amount_choice):
    #         slot_pattern_flag = False        
    # elif is_float(payment_amount_choice.replace(",","")):
    #     payment_amount_choice = payment_amount_choice.replace(",","")
    if validate_only_integers(payment_amount_choice):
        pass
    else:
        slot_pattern_flag = False
    
    if slot_pattern_flag:
        # print(f"payment_amount_choice ==> {payment_amount_choice}")
        slot_payment_amount_choice = get_amount(payment_amount_choice)
        # print(f"Extracted input.... {slot_payment_amount_choice}")
        slot_payment_amount_choice_temp = str(slot_payment_amount_choice).replace(",","")
        slot_payment_amount_choice_temp = float(slot_payment_amount_choice_temp)
        slot_min_amount_limit_t = str(slot_min_amount_limit).replace(",","")
        slot_min_amount_limit_t = float(slot_min_amount_limit_t)
        slot_max_amt_t = str(slot_max_amt).replace(",","")
        slot_max_amt_t = float(slot_max_amt)
        if slot_payment_amount_choice_temp <= slot_max_amt_t and slot_payment_amount_choice_temp >= slot_min_amount_limit_t and slot_payment_amount_choice_temp%10 == 0.0:
            slot_reinput = "no"
        elif slot_payment_amount_choice_temp < slot_min_amount_limit_t:
            slot_reinput = "min_amt"
        elif slot_payment_amount_choice_temp > slot_max_amt_t:
            slot_reinput = "max_amt"
        elif slot_payment_amount_choice_temp%10!=0.0:
            slot_reinput = "amt_inv"
        else:
            slot_reinput = "invalid_amount"
            
    
        if slot_payment_amount_choice != "not valid":
            if slot_payment_amount_choice == "0":
                # print("user entered 0...")
                slot_reinput = "invalid_amount"
            # else:
                # print("user entered valid amount....")
        else:
            # print("user entered invalid input...")
            slot_reinput = "invalid_amount"
        # print(f"slot_reinput====> {slot_reinput}")
    else:
        slot_reinput = "invalid_amount"
        
    # print("slot_payment_amount_choice_temp ===>",slot_payment_amount_choice_temp)
    # print("type of slot_payment_amount_choice_temp ===>",type(slot_payment_amount_choice_temp))
    # print("slot_max_amt_t ===>",slot_max_amt_t)
    # print("type of slot_max_amt_t ===>",type(slot_max_amt_t))
    # print("slot_min_amount_limit_t ===>",slot_min_amount_limit_t)
    # print("type of slot_min_amount_limit_t ===>",type(slot_min_amount_limit_t))
    # print("slot_reinput ===>",slot_reinput)
    
    slot_min_amount_limit_temp_val = slot_min_amount_limit
    
    
