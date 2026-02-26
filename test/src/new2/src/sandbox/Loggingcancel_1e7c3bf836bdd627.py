def run():
    global slot_txn_log_to_producer
    global slot_interactive_list_title
    global slot_interactive_list_subtitle
    global slot_btn_list
    global slot_etb_menu_btn_list
    global channel_id
    slot_txn_log_to_producer = log_stage("Final Response","User Aborted", "Offer" + f" :  {slot_sia_initiation_channel}")
    
    slot_interactive_list_title = "Main Menu"
    slot_interactive_list_subtitle = "All Banking Services"
    slot_btn_list = slot_etb_menu_btn_list
