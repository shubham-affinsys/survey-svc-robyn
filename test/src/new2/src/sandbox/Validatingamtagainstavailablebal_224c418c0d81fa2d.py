def run():
    global slot_abort
    global slot_user_acc_amt
    global slot_max_amt_acc
    global slot_user_amount_input
    global slot_max_amt_acc
    global slot_user_acc_amt
    global slot_user_amount_input
    global slot_user_amount_input_temp
    global slot_user_amount_input
    global slot_max_amt_acc
    global slot_user_acc_amt
    global slot_abort
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_user_amount_input
    global slot_user_amount_input
    global slot_abort
    global slot_user_amount_input
    global slot_user_amount_input
    global slot_max_amt_acc
    global slot_user_acc_amt
    global slot_min_amt
    global slot_user_amount_input
    global slot_min_amt
    global slot_max_amt_acc
    global slot_min_amt
    global slot_user_amount_input
    global slot_max_amt
    global slot_user_amount_input
    global slot_user_acc_amt
    global slot_max_amt_acc
    global slot_min_amt
    global slot_abort
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_user_acc_amt
    global slot_user_amount_input
    global slot_user_acc_amt
    global slot_abort
    global slot_abort
    global slot_user_acc_list
    #import re
    slot_abort = ""
    #slot_user_amount_input = re.findall(r'[\d]+[.,\d]+|[\d]*[.][\d]+|[\d]+',slot_user_amount_input)
    #slot_user_amount_input = slot_user_amount_input[0]
    #slot_user_amount_input = slot_user_amount_input.replace(",","")
    
    slot_user_acc_amt = str(slot_user_acc_amt).replace(",","")
    slot_max_amt_acc = slot_user_acc_list[0]['balance'].replace(",","")
    #slot_min_amt =  slot_min_amt.replace(",","")
    #slot_max_amt = slot_max_amt.replace(",","")
    
    slot_user_amount_input = float(slot_user_amount_input)  
    slot_max_amt_acc = float(slot_max_amt_acc)
    slot_user_acc_amt = float(slot_user_acc_amt)
    #slot_min_amt = float(slot_min_amt)
    #slot_max_amt = float(slot_max_amt)
    
    print("slot_user_amount_input",type(slot_user_amount_input))
    print("slot_max_amt_acc",type(slot_max_amt_acc))
    print("slot_user_acc_amt",type(slot_user_acc_amt))
    print("slot_min_amt",type(slot_min_amt))
    
    if slot_user_amount_input>=slot_min_amt and slot_max_amt_acc>=slot_min_amt and slot_user_amount_input<=slot_max_amt and slot_user_amount_input<=slot_user_acc_amt:
        slot_abort = "no"
        slot_interactive_list_title = "Main Menu"
        interactive_list_subtitle = "All Banking Services"
    
    elif slot_max_amt_acc<slot_min_amt:
        slot_abort = "no sufficient bal"
        slot_interactive_list_title = "Main Menu"
        interactive_list_subtitle = "All Banking Services"
        
    elif slot_user_amount_input>slot_user_acc_amt:
        slot_abort = "yes"
    else:
        slot_abort = "yes"
       
    slot_user_amount_input = "%.2f" % slot_user_amount_input
    print(slot_user_amount_input)
    print("slot_abort_amt_check",slot_abort)
    slot_user_amount_input_temp=customize_amount(slot_user_amount_input)
