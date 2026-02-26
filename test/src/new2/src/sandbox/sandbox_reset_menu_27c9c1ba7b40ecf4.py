def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_lead_sub_category_display
    global slot_lead_product_type
    global slot_product_display_name
    global slot_product_name
    global slot_product_type
    global slot_lead_sub_category_display
    global slot_lead_sub_category_display
    global slot_lead_sub_category_display
    global slot_lead_product_category
    global slot_lead_sub_category
    global slot_lead_product_category
    global slot_lead_product_category
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    slot_lead_sub_category_display = " ".join([str(i).replace("~","").upper() if "~" in i else str(i).title() for i in slot_lead_sub_category.split("_") ])
    
    
    slot_lead_product_type = (
        slot_lead_product_category.replace("_", " ").title()
        + " -<br>"
        + slot_lead_sub_category_display
    )    
    
    
    slot_product_display_name = (
        slot_lead_product_category.replace("_", " ").title()
        + " - "
        + slot_lead_sub_category_display
    )
    
    slot_product_name = slot_lead_product_category.replace("_", " ").title()
    slot_product_type = slot_lead_sub_category_display
    
