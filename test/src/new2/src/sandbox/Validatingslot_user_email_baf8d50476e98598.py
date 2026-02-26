def run():
    global slot_user_email
    global slot_email
    global slot_user_email
    valid_email = "no"
    
    is_valid_email = validate_email(slot_user_email)
    print("is_valid_email --> ", is_valid_email)
    
    if is_valid_email:
        valid_email = "yes"
        slot_email = slot_user_email
        
