def run():
    global slot_interactive_list_title
    global slot_btn_list
    global interactive_list_subtitle
    global slot_customer_type_core
    global slot_interactive_list_title
    global slot_btn_list
    global slot_etb_menu_btn_list
    global interactive_list_subtitle
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn_list
    global slot_ntb_menu_btn_list
    slot_interactive_list_title = ""
    slot_btn_list = []
    interactive_list_subtitle = ""
    
    if slot_customer_type_core == "etb":
        slot_interactive_list_title = "Main Menu"
        slot_btn_list = slot_etb_menu_btn_list
        interactive_list_subtitle = "All Banking Services"
    else:
        slot_interactive_list_title = "Main Menu"
        interactive_list_subtitle = "All Banking Services"
        slot_btn_list = slot_ntb_menu_btn_list
    
