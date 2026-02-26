def run():
    global slot_reset_pin_link
    global slot_reset_pin_response
    suffix = slot_reset_pin_response["reset_password_url"][51:]
    
    slot_reset_pin_link = FORGET_PIN_URL + suffix
