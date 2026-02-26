def run():
    global slot_interactive_list_title
    global slot_btn_list
    global slot_etb_menu_btn_list
    global slot_txn_log_to_producer
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = slot_etb_menu_btn_list
    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","User Does not know ATM ID")
