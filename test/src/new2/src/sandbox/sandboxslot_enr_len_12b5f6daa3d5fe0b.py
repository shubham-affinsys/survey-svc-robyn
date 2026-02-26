def run():
    global slot_epp_master_button_list
    global slot_epp_master_button_list
    global slot_enr_len
    global slot_epp_master_button_list
    global slot_selected_epp
    # slot_epp_master_button_list = list(filter(lambda x:x!=slot_selected_epp,slot_epp_master_button_list))
    
    tmp = []
    
    for button in slot_epp_master_button_list:
        if button.get("payload").lower() != slot_selected_epp.lower():
            tmp.append(button)
        
    slot_epp_master_button_list = tmp
    
    
    slot_enr_len = len(slot_epp_master_button_list)
