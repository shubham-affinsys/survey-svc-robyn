def run():
    global slot_customer_support_query
    global slot_customer_support_abort
    global slot_customer_support_abort
    global slot_customer_support_query
    global slot_customer_support_query
    global slot_customer_support_query
    global slot_customer_support_query
    global slot_customer_support_query
    slot_customer_support_query = slot_customer_support_query.lower()
    
    if "agent" in slot_customer_support_query or "person" in slot_customer_support_query or "customer" in slot_customer_support_query:
        slot_customer_support_abort="no"
    else:
        slot_customer_support_abort = slot_customer_support_query
        
