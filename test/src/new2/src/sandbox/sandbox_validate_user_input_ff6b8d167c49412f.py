def run():
    global slot_reinput
    global slot_lead_sub_category
    global slot_reinput
    global slot_lead_product_type_list
    slot_reinput = "yes"
    
    if slot_lead_sub_category in [i.get("payload") for i in slot_lead_product_type_list]:
        slot_reinput = "no"
