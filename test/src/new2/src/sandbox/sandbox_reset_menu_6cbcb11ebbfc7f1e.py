def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_lead_product_type
    global slot_lead_sub_category
    global slot_lead_product_category
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    
    slot_lead_product_type = slot_lead_product_category.replace("_"," ").title() +" -<br>" + slot_lead_sub_category.replace("_"," ").title()
