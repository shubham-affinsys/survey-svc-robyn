def run():
    global user_acc_choice
    global slot_invalid_choice
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global user_acc_choice
    global slot_invalid_choice
    global slot_invalid_choice
    global user_acc_choice
    global user_acc_choice
    global user_acc_choice
    global user_acc_choice
    global user_acc_choice
    global user_acc_choice
    global slot_invalid_choice
    global slot_btn
    global user_acc_choice
    user_acc_choice=user_acc_choice.lower()
    slot_invalid_choice = "yes"
    import re
    user_input_list = re.split(r';|,|\.| ', user_acc_choice)
    # print("user_input_list",user_input_list)
    # print("slot_user_acc_dict",slot_user_acc_dict)
    for i in user_input_list:
        for j in slot_user_acc_dict:
            if i==j:
                slot_invalid_choice = "no"
    
    print("user_acc_choice ===> ", user_acc_choice)
    
    if user_acc_choice not in [x['payload'] for x in slot_btn]:
        slot_invalid_choice = "yes"
    
    
    if user_acc_choice.lower() in ["cancel", "cancel logout", "exit"]:
        slot_invalid_choice = "no"
        user_acc_choice = "cancel"
    
    if ("sub-menu" in user_acc_choice) or ("submenu" in user_acc_choice) or ("sub menu" in user_acc_choice):
        user_acc_choice = "sub menu"
        
