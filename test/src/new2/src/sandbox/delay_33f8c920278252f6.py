def run():
    global slot_user_amount_input_tt
    global slot_user_amount_input
    global IMAGE_TIME_DELAY
    from datetime import datetime
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_user_amount_input_tt = 'AED' + ' ' + customize_amount(slot_user_amount_input)