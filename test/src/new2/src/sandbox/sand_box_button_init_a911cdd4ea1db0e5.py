def run():
    global slot_banks_button_list
    global slot_selection_needed
    global slot_selected_bank
    global slot_selection_needed
    global slot_banks_master_button_list
    global slot_banks_button_list
    global slot_banks_master_button_list
    global slot_banks_master_button_list
    global slot_page_pointer
    global slot_banks_button_list
    global slot_page_pointer
    global slot_banks_master_button_list
    global slot_banks_button_list
    global slot_banks_button_list
    global slot_banks_button_list
    global slot_banks_button_list
    global WINDOW_SIZE
    import math
    
    def get_button_list(window_size,pointer,master_list):
        if pointer == 0:
            return master_list[0:window_size-1],True,False
        else:
            start = (window_size - 1) + (pointer-1) * (window_size - 2)
            end = start +window_size-2
            return master_list[start:end],bool(master_list[end:]),True
    
    ############################
    
    _WINDOW_SIZE = get_env_or_default("LL_WINDOW_SIZE",6)
    
    slot_banks_button_list = []
    slot_selection_needed = "yes"
    if len(slot_banks_master_button_list) == 1:
        slot_selected_bank = slot_banks_button_list[0].get("payload")
        slot_selection_needed = "no"
    
    else:
        if len(slot_banks_master_button_list) <= _WINDOW_SIZE:
            slot_banks_button_list = slot_banks_master_button_list
    
        else:
            if "slot_page_pointer" not in locals() and (
                "slot_page_pointer" not in globals()
            ):
                slot_page_pointer = 0
    
            slot_banks_button_list, next_possilble, prev_possilble = get_button_list(
                _WINDOW_SIZE, slot_page_pointer, slot_banks_master_button_list
            )
            if prev_possilble:
                slot_banks_button_list = [(il_row("Previous ⬅️","previous")),]+slot_banks_button_list
    
            if next_possilble:
                slot_banks_button_list.append(il_row("Next ➡", "next"))
    
    
    
    
    
    
            # for row in slot_banks_master_button_list[
            #     slot_page_pointer * WINDOW_SIZE : (slot_page_pointer + 1) * WINDOW_SIZE
            # ]:
            #     slot_banks_button_list.append(row)
    
            # if slot_page_pointer + 1 != math.ceil(
            #     len(slot_banks_master_button_list) / WINDOW_SIZE
            # ):
            #     slot_banks_button_list.append(il_row("Next ➡","next"))
    
