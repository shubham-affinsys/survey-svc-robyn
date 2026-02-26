def run():
    global slot_reinput
    global slot_selected_bank
    global slot_page_pointer
    global slot_selected_bank
    global slot_page_pointer
    global slot_reinput
    
    slot_reinput = "yes"
    if slot_selected_bank == "next":
        slot_page_pointer+=1
    
    elif slot_selected_bank == "previous":
        slot_page_pointer-=1
    
    else:
        slot_reinput = "no"
    
