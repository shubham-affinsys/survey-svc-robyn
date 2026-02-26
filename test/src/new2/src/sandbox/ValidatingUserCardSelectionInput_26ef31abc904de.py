def run():
    global slot_reinput
    global slot_selected_card_payment_state
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_card_num
    global slot_due_date
    global slot_abort
    global slot_reinput
    global slot_selected_card_payment_state
    global slot_reinput
    global slot_no_due_msg
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    from datetime import datetime
    # print("input from user for card selection ====> ", slot_user_card_choice)
    slot_reinput = "yes"
    slot_selected_card_payment_state = "due"
    if slot_user_card_choice in slot_user_card_dict:
        slot_card_num = slot_user_card_dict[slot_user_card_choice]["card_num"]
        slot_due_date = slot_user_card_dict[slot_user_card_choice]["due_date"]
        slot_abort = "no"
        slot_reinput = "no"
        # print("card number",slot_card_num)
        # print("slot_due_date",slot_due_date)
        if slot_user_card_dict[slot_user_card_choice]["dues"] == "no":
            # print("selected card doesnt have any dues... ", slot_user_card_dict[slot_user_card_choice]["outstanding_amt"])
            slot_selected_card_payment_state = slot_reinput = "no due"
            slot_no_due_msg = "You dont have any outstanding due (AED " + customize_amount(slot_user_card_dict[slot_user_card_choice]["outstanding_amt"]) +") for the selected card. You can enter the amount you want to pay in advance or click on cancel to exit."
            # print("slot_no_due_msg ===> ", slot_no_due_msg)
    else:
        # print("user entered invalid input...")
        pass
