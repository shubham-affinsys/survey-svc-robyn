def run():
    global slot_company_buttons
    global slot_ipo_data_dict
    global slot_company_buttons
    slot_company_buttons = []
    
    for i in slot_ipo_data_dict.keys():
        slot_company_buttons.append({
            "title":f"{i}".title(),
            "payload":f"{i}",
            "type":"payload"
        })
