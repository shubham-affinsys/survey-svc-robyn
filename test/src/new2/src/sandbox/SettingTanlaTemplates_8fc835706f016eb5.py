def run():
    global slot_3x1_tanla_templates_to_use
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn_list
    global slot_customer_type_core
    global slot_btn_list
    global slot_ntb_menu_btn_list
    global slot_btn_list
    global slot_etb_menu_btn_list
    slot_3x1_tanla_templates_to_use = get_env_or_default("ENV_3x1_TANLA_TEMPLATES", "UAT").lower()
    
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    slot_btn_list = ""
    
    if slot_customer_type_core == "ntb":
        slot_btn_list = slot_ntb_menu_btn_list
    else:
        slot_btn_list = slot_etb_menu_btn_list
