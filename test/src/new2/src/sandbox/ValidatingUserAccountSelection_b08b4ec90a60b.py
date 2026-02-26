def run():
    global slot_reinput
    global user_acc_choice
    global slot_user_acc_dict
    global slot_reinput
    global slot_acc_num
    global slot_branch_id
    global slot_joint_acc_flag
    global slot_otp_message
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_user_acc_dict
    global user_acc_choice
    global slot_card_num
    global slot_payment_amount_choice
    #print("User Accounts Dict ===> ", slot_user_acc_dict)
    
    slot_reinput = "yes"
    if user_acc_choice in slot_user_acc_dict:
        slot_reinput = "no"
        #print("user chosen valid account... setting account number...")
        slot_acc_num = slot_user_acc_dict[user_acc_choice]["acc_num"]
        slot_branch_id = slot_user_acc_dict[user_acc_choice]["branch_id"]
        slot_joint_acc_flag = slot_user_acc_dict[user_acc_choice]["joint_acc_flag"]
        slot_otp_message = "is your OTP for Credit Card payment of AED " + customize_amount(slot_payment_amount_choice) + " for card ending with " + slot_card_num[-4:] + " via DIB WhatsApp Banking. Valid for 5 mins only. Never share your OTP with anyone"
        #print("slot_otp_message ===> ", slot_otp_message)
        #print("User account number.... ", slot_acc_num)
    #else:
        #print("user entered invlaid input... asking to pic account again...")
        
