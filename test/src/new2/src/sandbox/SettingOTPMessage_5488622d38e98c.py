def run():
    global slot_otp_message
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_card_num
    global slot_payment_amount_choice
    slot_otp_message = "is your OTP for Credit Card payment of AED " + customize_amount(slot_payment_amount_choice) + " for card ending with "+ slot_card_num[-4:] + " via DIB alt on WhatsApp. Valid for 5 mins only. Never share your OTP with anyone"
    # slot_otp_message = "for Credit Card payment of AED " + customize_amount(slot_payment_amount_choice) + " for card ending with " + slot_card_num[-4:] + " via DIB WhatsApp Banking. Valid for 5 mins only. Never share your OTP with anyone"
    # print("slot_otp_message ===> ", slot_otp_message)
    interactive_list_subtitle = "All Banking Services"
    slot_interactive_list_title = "Main Menu"
