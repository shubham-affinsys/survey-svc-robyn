def run():
    global slot_appointment_type
    global slot_abort
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn_list
    global slot_appointment_type
    global slot_form_exit_not_graceful
    global slot_forms_response
    global slot_abort
    global slot_forms_response
    global slot_abort
    global slot_proceed_form_status
    global slot_abort
    global slot_customer_type_core
    global slot_btn_list
    global slot_ntb_menu_btn_list
    global slot_btn_list
    global slot_etb_menu_btn_list
    global slot_appointment_type
    slot_appointment_type = "2"
    print(f"slot_appointment_type ===> {slot_appointment_type}")
    
    if slot_appointment_type == "2":
        slot_form_exit_not_graceful = "no"
        
    
    slot_abort = "no"
    
    if "service_failed" in slot_forms_response:
        slot_abort = "service_failed"
        
    if "service_invalid_response" in slot_forms_response:
        slot_abort = "service_invalid_response"
        
    if slot_proceed_form_status == "non affordable":
        slot_abort = "non affordable"
        
    
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    slot_btn_list = ""
    
    if slot_customer_type_core == "ntb":
        slot_btn_list = slot_ntb_menu_btn_list
    else:
        slot_btn_list = slot_etb_menu_btn_list
