def run():
    global slot_abort
    global slot_abort
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_category
    slot_abort = "no"
    
    if slot_category.lower() not in ["individual", "institutional", "employee"]:
        slot_abort = "invalid"
    else:
        slot_interactive_list_title = "Main Menu"
        interactive_list_subtitle = "All Banking Services"
