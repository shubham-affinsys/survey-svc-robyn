def run():
    global slot_forms_continue
    global slot_forms_continue
    global slot_forms_wait
    slot_forms_continue = "no"
    
    import json
    
    try:
        data = json.loads(slot_forms_wait)
        data = json.loads(data)
        slot_forms_continue = "yes"
    except Exception as e:
        print(e)
    
