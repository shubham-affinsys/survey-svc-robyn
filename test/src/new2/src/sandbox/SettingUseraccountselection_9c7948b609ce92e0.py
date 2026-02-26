def run():
    global slot_acc_num
    global slot_branch_id
    global slot_user_acc_amt
    global slot_user_acc_input
    global slot_interactive_list_title
    global interactive_list_subtitle
    global user_acc_choice
    global slot_user_acc_amt
    global slot_acc_num
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_acc_num
    global slot_acc_num
    global slot_acc_num
    global slot_acc_num
    #user_acc_choice = int(user_acc_choice)
    #user_acc_choice = user_acc_choice-1
    print("user acc choice",user_acc_choice)
    slot_acc_num = slot_user_acc_dict[user_acc_choice]["acc_num"]
    slot_branch_id = slot_user_acc_dict[user_acc_choice]["branch_id"]
    slot_user_acc_amt = slot_user_acc_dict[user_acc_choice]["balance"]
    print("slot_user_acc_amt",slot_user_acc_amt)
    print("user acc",slot_acc_num)
    slot_user_acc_input = slot_acc_num[:3] + "-" + slot_acc_num[3:6]+"-"+slot_acc_num[6:8]+"XXXXX-"+ slot_acc_num[-2:]
                
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
