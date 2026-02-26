def run():
    global slot_link_sliced
    global slot_efr_btn
    global slot_link_sliced
    global slot_link
    # slot_link_sliced = slot_link[29:]
    slot_link_sliced = slot_link.split("dib.ae/")[-1].strip()
    
    
    slot_efr_btn = [
        {
            "title": "EFR LINK",
            "payload": slot_link_sliced,
            "type":"payload"
       
        },
        {},
        {}
        ]
