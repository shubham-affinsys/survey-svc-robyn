def run():
    global slot_pattern_flag
    global slot_reinput
    global slot_pattern_flag
    global payment_amount_choice
    global slot_pattern_flag
    global slot_payment_amount_choice
    global slot_reinput
    global slot_reinput
    global payment_amount_choice
    global slot_payment_amount_choice
    global slot_reinput
    global slot_reinput
    global slot_payment_amount_choice
    global slot_payment_amount_choice
    global slot_amt_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    slot_pattern_flag = True
    slot_reinput = "no"
    # payment_amount_choice = payment_amount_choice.lower().strip(" ")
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
        print(f"Extracted input.... {slot_payment_amount_choice}")
        slot_reinput = "no"
        if slot_payment_amount_choice != "not valid":
            if float(slot_payment_amount_choice) == 0.0:
                # print("user entered 0...")
                slot_reinput = "invalid_amount"
                print("checking outstanding_amt... ", slot_user_card_dict[slot_user_card_choice]["outstanding_amt"])
                if float(slot_user_card_dict[slot_user_card_choice]["outstanding_amt"]) > 0:
                    print("in if of outstanding_amt...")
                else:
                    slot_amt_choice = []
                    
            # else:
                # print("user entered valid amount....")
        else:
            # print("user entered invalid input...")
            slot_reinput = "invalid_amount"
        # print(f"slot_reinput====> {slot_reinput}")
    else:
        slot_reinput = "invalid_amount"
