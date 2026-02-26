def run():
    global slot_active_form
    global slot_txn_log_to_producer
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn_list
    global channel_id
    global slot_customer_type_core
    global slot_btn_list
    global slot_ntb_menu_btn_list
    global slot_btn_list
    global slot_etb_menu_btn_list
    slot_active_form = None
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted", "ETB Margin Money Payment")
    
    
    
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    slot_btn_list = ""
    
    if slot_customer_type_core == "ntb":
        slot_btn_list = slot_ntb_menu_btn_list
    else:
        slot_btn_list = slot_etb_menu_btn_list
