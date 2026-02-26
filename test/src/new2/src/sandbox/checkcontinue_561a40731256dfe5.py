def run():
    global slot_forms_continue
    global slot_forms_continue
    global slot_forms_wait
    slot_forms_continue = "no"
    
    import json
    
    try:
        json.loads(slot_forms_wait)
        slot_forms_continue = "yes"
    except:
        pass
    
