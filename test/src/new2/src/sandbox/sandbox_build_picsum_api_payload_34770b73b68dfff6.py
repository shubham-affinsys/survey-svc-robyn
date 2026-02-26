def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_rows
    global slot_picsum_clr_conf_rows
    slot_picsum_clr_conf_rows = []
    
    for k,v in slot_picsum_rows.items():
        slot_picsum_clr_conf_rows.append({
            "name":k,"value":v,"bold":"True"
        })
