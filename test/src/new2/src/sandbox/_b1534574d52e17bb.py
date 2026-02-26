def run():
    global slot_link_sliced
    global slot_counter_afford
    global slot_affor_btn
    global slot_affordability_done
    global slot_link_sliced
    global slot_affordability_link
    # slot_link_sliced = slot_affordability_link[29:]
    slot_link_sliced = slot_affordability_link.split("dib.ae/")[-1].strip()
    
    slot_counter_afford = 0
    slot_affor_btn = [
        {
            "title": "Afford LINK",
            "payload": slot_link_sliced,
            "type":"payload"
       
        }
        ]
    
    slot_affordability_done = None
        
    # slot_FirstInstallmentAmount_temp = customize_amount(slot_FirstInstallmentAmount)
    
    
    
