def run():
    global slot_abort
    global slot_user_amount_input
    global slot_amt_multiple
    global slot_amt_multiple
    global slot_min_amt
    global slot_max_amt
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt
    global slot_abort
    global slot_abort
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt
    global slot_abort
    global slot_amt_multiple
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt
    global slot_abort
    global slot_user_amount_input
    global slot_amt_multiple
    global slot_abort
    global slot_abort
    global slot_user_amount_input
    global slot_min_amt
    global slot_user_amount_input
    global slot_max_amt
    global slot_amt_multiple
    global slot_min_amt
    global slot_max_amt
    global slot_user_amount_input
    global slot_amt_multiple
    import re
    slot_abort = ""
    # slot_user_amount_input = re.findall(r'[\d]+[.,\d]+|[\d]*[.][\d]+|[\d]+',slot_user_amount_input)
    # slot_user_amount_input = slot_user_amount_input[0]
    # slot_user_amount_input = slot_user_amount_input.replace(",","")
    
    if validate_only_integers(slot_user_amount_input):
        
    
    
        slot_amt_multiple =  str(slot_amt_multiple).replace(",","")
        slot_amt_multiple = float(slot_amt_multiple)
        
        
        
        slot_min_amt =  str(slot_min_amt).replace(",","")
        slot_max_amt = str(slot_max_amt).replace(",","")
        slot_user_amount_input = float(slot_user_amount_input)
        slot_min_amt = float(slot_min_amt)
        slot_max_amt = float(slot_max_amt)
        slot_abort = "no"
        
        
        print("slot_user_amount_input",slot_user_amount_input)
        print("slot_min_amt",slot_min_amt)
        print("slot_max_amt",slot_max_amt)
        print("slot_abort",slot_abort)
        x = slot_user_amount_input%slot_amt_multiple
        print("slot_user_amount_input%slot_amt_multiple",x)
        
        if slot_user_amount_input<slot_min_amt or slot_user_amount_input>slot_max_amt or slot_user_amount_input%slot_amt_multiple>0:
            slot_abort = "yes"
        else:
            slot_abort = "no"
    else:
        slot_abort = "yes"
        
    print("slot_user_amount_input",slot_user_amount_input)
    print("slot_min_amt",slot_min_amt)
    print("slot_max_amt",slot_max_amt)
    print("slot_abort",slot_abort)
