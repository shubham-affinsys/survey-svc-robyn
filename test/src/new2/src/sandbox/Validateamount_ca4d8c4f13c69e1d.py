def run():
    global slot_abort
    global slot_user_amount_input
    global slot_user_amount_input
    global slot_abort
    global slot_abort
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt
    global slot_abort
    global slot_user_amount_input
    global slot_abort
    global slot_user_amount_input_temp
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt_acc
    global slot_min_amt
    global slot_user_amount_input
    global slot_max_amt
    global slot_user_amount_input
    global slot_user_acc_amt
    global slot_user_amount_input
    global slot_max_amt_acc
    global slot_min_amt
    global slot_abort
    global slot_user_amount_input
    global slot_amt_multiple
    global slot_user_amount_input
    global slot_user_acc_amt
    global slot_abort
    global slot_abort
    import re
    
    slot_abort = ""
    # slot_user_amount_input = re.findall(r'[\d]+[.,\d]+|[\d]*[.][\d]+|[\d]+',slot_user_amount_input)
    # slot_user_amount_input = slot_user_amount_input[0]
    # slot_user_amount_input = slot_user_amount_input.replace(",","")
    if validate_only_integers(slot_user_amount_input):
        slot_user_amount_input = float(slot_user_amount_input)
        slot_abort = "no"
    
        if (
            slot_user_amount_input >= slot_min_amt
            and slot_max_amt_acc >= slot_min_amt
            and slot_user_amount_input <= slot_max_amt
            and slot_user_amount_input <= slot_user_acc_amt
            and slot_user_amount_input % slot_amt_multiple == 0
        ):
            slot_abort = "no"
            slot_user_amount_input_temp = customize_amount(slot_user_amount_input)
        elif slot_max_amt_acc < slot_min_amt:
            slot_abort = "no sufficient bal"
        elif slot_user_amount_input > slot_user_acc_amt:
            slot_abort = "yes"
        else:
            slot_abort = "yes"
    else:
        slot_abort = "invalid"
    
    print("slot_user_amount_input", slot_user_amount_input)
    print("slot_min_amt", slot_min_amt)
    print("slot_max_amt", slot_max_amt)
    print("slot_abort re input", slot_abort)
    
