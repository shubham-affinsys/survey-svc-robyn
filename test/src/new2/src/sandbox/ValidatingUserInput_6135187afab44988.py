def run():
    global slot_invalid_choice
    global slot_user_tenor_dict
    global user_acc_choice
    global slot_invalid_choice
    # user_acc_choice=user_acc_choice.lower()
    # slot_invalid_choice = "yes"
    # import re
    # user_input_list = re.split(r';|,|\.| ', user_acc_choice)
    # # print("user_input_list",user_input_list)
    # # print("slot_user_acc_dict",slot_user_acc_dict)
    # for i in user_input_list:
    #     for j in slot_user_tenor_dict:
    #         if i==j.lower():
    #             slot_invalid_choice = "no"
    # if ("sub-menu" in user_acc_choice) or ("submenu" in user_acc_choice) or ("sub menu" in user_acc_choice):
    #     user_acc_choice = "sub menu"
        
    user_acc_choice_temp = user_acc_choice.lower()
    slot_invalid_choice = "yes"
    import re
    
    user_acc_choice_temp = user_acc_choice_temp.replace(";","").replace(",","").replace(".","")
    print(user_acc_choice_temp)
    for j in slot_user_tenor_dict:
        print(f"j {j}")
        if user_acc_choice_temp == j.lower():
            slot_invalid_choice = "no"
    if ("sub-menu" in user_acc_choice_temp) or ("submenu" in user_acc_choice_temp) or ("sub menu" in user_acc_choice_temp):
        user_acc_choice_temp = "sub menu"
    
