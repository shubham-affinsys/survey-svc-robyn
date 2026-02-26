def run():
    global slot_customer_support_query
    global slot_customer_support_abort
    global intent
    global slot_customer_support_abort
    global slot_customer_support_query
    global slot_customer_support_abort
    global slot_customer_support_timer
    global slot_customer_support_abort
    global slot_customer_support_query
    global slot_customer_support_query
    global slot_customer_support_query
    global slot_customer_support_query
    slot_customer_support_query = slot_customer_support_query.lower()
    
    slot_customer_support_abort = "yes"
    
    if intent == "connectAgent":
        slot_customer_support_abort="direct_agent"
    elif "agent" in slot_customer_support_query or "person" in slot_customer_support_query or "customer" in slot_customer_support_query:
        slot_customer_support_abort="no"
        slot_customer_support_timer += 1
    else:
        slot_customer_support_abort = slot_customer_support_query
