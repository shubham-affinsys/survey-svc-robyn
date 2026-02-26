def run():
    global slot_interactive_list_title
    global slot_btn_list_inv_ser
    global slot_etb_menu_btn_list
    global slot_btn_list_inv_ser
    slot_interactive_list_title = "Main Menu"
    slot_btn_list_inv_ser = [{
            "title": "IPO Subscription",
            "payload": "suggestion",
            "type": "payload",
        },]
    slot_btn_list_inv_ser.extend(slot_etb_menu_btn_list)
    
