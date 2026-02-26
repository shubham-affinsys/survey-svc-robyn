def run():
    global slot_customer_support_timer
    global slot_through_menu
    global slot_through_menu
    global slot_customer_support_timer
    global slot_through_menu
    global intent
    slot_customer_support_timer = 0
    
    slot_through_menu = "no"
    from cache import cache
    print(original_message)
    
    if original_message == "agent from_menu":
        slot_through_menu = "yes"
        slot_customer_support_timer = 2
    
    if original_message.lower() == "connectagent":
        slot_through_menu = "direct_agent"
        intent = "connectAgent"
