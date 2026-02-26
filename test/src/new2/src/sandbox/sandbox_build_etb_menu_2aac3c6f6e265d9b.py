def run():
    global slot_interactive_list_title
    global slot_btn_list
    global slot_etb_menu_btn_list
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_txn_log_to_producer
    global channel_id
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = slot_etb_menu_btn_list
    
    interactive_list_subtitle = "All Banking Services"
    
    slot_interactive_list_title = "Main Menu"
    
    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Duplicate Service Request Found")
