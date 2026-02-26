def run():
    global slot_change_pin_link
    global slot_change_pin_response
    # the suffix url is wrong so changing it 
    suffix = slot_change_pin_response["change_password_url"][51:]
    
    slot_change_pin_link = CHANGE_PIN_URL + suffix
