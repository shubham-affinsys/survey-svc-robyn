def run():
    global slot_link_sliced
    global slot_counter_contract
    global slot_contract_btn
    global slot_link_sliced
    global slot_contract_link
    # slot_link_sliced = slot_contract_link[29:]
    slot_link_sliced = slot_contract_link.split("dib.ae/")[-1].strip()
    
    slot_counter_contract = 0
    slot_contract_btn = [
        {
            "title": "Contract LINK",
            "payload": slot_link_sliced,
            "type":"payload"
       
        }
        ]
