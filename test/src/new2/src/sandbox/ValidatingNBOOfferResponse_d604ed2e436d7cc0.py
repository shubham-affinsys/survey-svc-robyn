def run():
    global slot_abort
    global slot_row
    global slot_msg
    global slot_nbo_offer_response
    import json
    response_nbo_offer=xml_to_dict(slot_nbo_offer_response)
    print(json.dumps(response_nbo_offer, indent=4))
    slot_abort = "yes"
    slot_row=[]
    slot_msg = ""
