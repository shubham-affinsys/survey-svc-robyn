def run():
    global slot_btn
    global slot_available_cash_limit_t
    global slot_available_cash_limit_payload
    global slot_btn
    global slot_available_cash_limit
    global slot_available_cash_limit_t
    global slot_available_cash_limit_payload
    global slot_available_cash_limit
    import math
    
    slot_btn = []
    slot_available_cash_limit_t = "AED "+ customize_amount(slot_available_cash_limit)
    # slot_available_cash_limit_t = str(math.floor(float(slot_available_cash_limit)))
    slot_available_cash_limit_payload = customize_amount(slot_available_cash_limit).replace(",","")
    slot_btn = [
        {
            "title": slot_available_cash_limit_t,
            "payload": slot_available_cash_limit_payload,
            "type":"payload"
       
        },{
            "title": "Cancel",
            "payload": "cancel",
            "type":"payload"
        }
        ]
