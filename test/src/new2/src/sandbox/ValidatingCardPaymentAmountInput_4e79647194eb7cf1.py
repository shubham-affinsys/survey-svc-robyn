def run():
    global slot_pattern_flag
    global slot_reinput
    global slot_min_amt_coc
    global payment_amount_choice
    global slot_pattern_flag
    global payment_amount_choice
    global slot_pattern_flag
    global slot_payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_available_cash_limit_temp
    global slot_available_cash_limit_temp
    global slot_min_amt_coc_temp
    global slot_reinput
    global slot_reinput
    global payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_available_cash_limit_temp
    global slot_min_amt_coc
    global slot_payment_amount_choice_temp
    global slot_available_cash_limit_temp
    global slot_reinput
    global slot_payment_amount_choice
    global slot_reinput
    global slot_payment_amount_choice_temp
    global slot_available_cash_limit_temp
    global slot_payment_amount_choice_temp
    global slot_min_amt_coc_temp
    global slot_payment_amount_choice_temp
    global slot_min_amt_coc_temp
    global slot_reinput
    global slot_reinput
    global slot_payment_amount_choice
    global slot_reinput
    global payment_amount_choice
    global slot_payment_amount_choice
    global slot_available_cash_limit
    slot_pattern_flag = True
    slot_reinput = "no"
    slot_min_amt_coc = "1000"
    payment_amount_choice = payment_amount_choice.lower().strip(" ")
    # if payment_amount_choice.startswith("aed"):
    #     payment_amount_choice = payment_amount_choice.replace("aed", "")
    #     payment_amount_choice = payment_amount_choice.replace(",","")
    #     if not is_float(payment_amount_choice):
    #         slot_pattern_flag = False        
    # elif is_float(payment_amount_choice.replace(",","")):
    #     payment_amount_choice = payment_amount_choice.replace(",","")
    if validate_amount(payment_amount_choice):
        pass
    else:
        slot_pattern_flag = False
    
    if slot_pattern_flag:
        # print(f"payment_amount_choice ==> {payment_amount_choice}")
        slot_payment_amount_choice = get_amount(payment_amount_choice)
        # print(f"Extracted input.... {slot_payment_amount_choice}")\
        slot_payment_amount_choice_temp = str(slot_payment_amount_choice).replace(",","")
        slot_payment_amount_choice_temp = float(slot_payment_amount_choice_temp)
        slot_available_cash_limit_temp = str(slot_available_cash_limit).replace(",","")
        slot_available_cash_limit_temp = float(slot_available_cash_limit_temp)
        #slot_min_amt_coc_temp = str(slot_min_amt_coc).replace(",","")
        slot_min_amt_coc_temp = float(slot_min_amt_coc)
        print("slot_payment_amount_choice_temp ===>",slot_payment_amount_choice_temp)
        print("slot_available_cash_limit_temp ===>",slot_available_cash_limit_temp)
        if slot_payment_amount_choice_temp <= slot_available_cash_limit_temp and slot_payment_amount_choice_temp>=slot_min_amt_coc_temp:
            slot_reinput = "no"
        elif slot_payment_amount_choice_temp < slot_min_amt_coc_temp:
            slot_reinput = "min_amt"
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
    
    print("slot_reinput ==>",slot_reinput)    
        
