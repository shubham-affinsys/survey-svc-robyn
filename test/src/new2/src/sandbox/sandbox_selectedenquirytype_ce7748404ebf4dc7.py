def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_lead_product_type
    global slot_product_type
    global channel_id
    global original_message
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    from cache import cache
    
    # original_message = cache.get(f"{channel_id}_original_message")
    
    
    slot_lead_product_type = original_message.replace(" leads", "")
    slot_product_type = original_message.replace(" leads", "")
    
