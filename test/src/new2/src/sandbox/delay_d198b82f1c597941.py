def run():
    global slot_btn_list
    global slot_customer_type_core
    global slot_btn_list
    global slot_ntb_menu_btn_list
    global slot_btn_list
    global slot_etb_menu_btn_list
    global IMAGE_TIME_DELAY
    from datetime import datetime
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_btn_list = ''
    if slot_customer_type_core == 'ntb':
        slot_btn_list = slot_ntb_menu_btn_list
    else:
        slot_btn_list = slot_etb_menu_btn_list
