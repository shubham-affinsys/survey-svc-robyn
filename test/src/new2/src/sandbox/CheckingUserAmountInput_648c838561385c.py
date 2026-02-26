def run():
    global slot_pattern_flag
    global slot_advance_required
    global slot_pattern_flag
    global slot_advance_required
    global slot_advance_required
    global slot_advance_required
    global slot_reinput
    global slot_ask_user
    global slot_reinput
    global slot_ask_user
    global slot_advance_required
    global slot_pattern_flag
    global slot_advance_required
    global slot_pattern_flag
    global slot_advance_required
    global slot_advance_required
    global slot_ask_user
    global slot_advance_required
    global slot_advance_required
    global slot_advance_required
    global slot_ask_user
    global slot_advance_required
    global slot_advance_required
    global slot_advance_required
    global slot_advance_required
    global slot_max_advance
    global slot_ask_user
    global slot_reinput
    global slot_advance_required
    slot_pattern_flag = True
    slot_advance_required = slot_advance_required.lower().strip(" ")
    if slot_advance_required.startswith("aed"):
        slot_advance_required = slot_advance_required.replace("aed", "")
        slot_advance_required = slot_advance_required.replace(",","")
        if not is_float(slot_advance_required):
            slot_pattern_flag = False        
    elif is_float(slot_advance_required.replace(",","")):
        slot_advance_required = slot_advance_required.replace(",","")
    else:
        slot_pattern_flag = False
    
    if slot_pattern_flag:
        #print("User input : ", slot_advance_required)
        slot_advance_required = get_amount(slot_advance_required)
        #print(f"Extracted input.... {slot_advance_required}")
        slot_reinput = "yes"
        slot_ask_user = "no"
        if slot_advance_required != "not valid":
            #print("user entered valid amount....")
            if float(slot_advance_required) > float(slot_max_advance):
                #print("user input is greater than the max eligible amount...")
                slot_ask_user = "enter_amount_within_limits"
            elif float(slot_advance_required) < 1000.0:
                #print("entered amount is less than 1000")
                slot_ask_user = "enter_amount_greaterthan_1000"
            else:
                #print("user input is within the max eligible amount..")
                slot_reinput = "no"
        else:
            #print("user entered invalid input...")
            slot_ask_user = "enter_valid_amount"
        #print(f"User Input Salary Advance amount ====> {slot_advance_required}")
        #print(f"slot_ask_user ==> {slot_ask_user}, slot_reinput ===> {slot_reinput}")
    else:
        slot_reinput = "yes"
        slot_ask_user = "enter_valid_amount"
