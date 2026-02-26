def run():
    global slot_epp_button_list
    global slot_selection_needed
    global slot_epp_button_list
    global slot_epp_master_button_list
    global slot_page_pointer
    global slot_page_pointer
    global slot_epp_master_button_list
    global slot_epp_master_button_list
    global slot_epp_button_list
    global slot_page_pointer
    global slot_epp_button_list
    global slot_epp_button_list
    global slot_page_pointer
    global slot_epp_button_list
    global slot_epp_button_list
    global slot_page_pointer
    global slot_epp_master_button_list
    global WINDOW_SIZE
    import math
    
    
    ############################
    
    _WINDOW_SIZE = int(WINDOW_SIZE)
    
    slot_epp_button_list = []
    slot_selection_needed = "yes"
    # if len(slot_epp_master_button_list) == 1:
    #     # slot_selected_epp = slot_epp_button_list[0].get("payload")
    #     # slot_selection_needed = "no"
    
    # else:
    if len(slot_epp_master_button_list)<=_WINDOW_SIZE:
        slot_epp_button_list = slot_epp_master_button_list.copy()
        if len(slot_epp_button_list) == 1:
            slot_epp_button_list.append({"title":"Cancel","payload":"cancel","description":""})
    
    else:
        if "slot_page_pointer" not in locals() and ("slot_page_pointer"  not in globals()):
            slot_page_pointer = 0
        
        if slot_page_pointer != 0 :
            slot_epp_button_list.append(il_row("Previous"))
        
        for row in slot_epp_master_button_list[slot_page_pointer*_WINDOW_SIZE:(slot_page_pointer+1)*_WINDOW_SIZE]:
            slot_epp_button_list.append(row)
        
        if slot_page_pointer+1 != math.ceil(len(slot_epp_master_button_list)/_WINDOW_SIZE):
            slot_epp_button_list.append(il_row("Next"))
    
