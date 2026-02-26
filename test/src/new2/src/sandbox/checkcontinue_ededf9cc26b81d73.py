def run():
    global slot_forms_continue
    global slot_forms_response
    global slot_forms_continue
    global slot_forms_wait
    global slot_forms_wait
    global slot_form_exit_not_graceful
    slot_forms_continue = "no"
    print(f"slot_forms_wait ===> {slot_forms_wait}")
    import json
    print(f"slot_form_exit_not_graceful ==> {slot_form_exit_not_graceful}")
    
    try:
        slot_forms_response = json.loads(slot_forms_wait)
        slot_forms_continue = "yes"
    except:
        pass
    
