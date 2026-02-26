def run():
    global slot_btn
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt_temp
    global slot_min_amount_limit_temp_val
    global slot_btn
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_max_amt
    global slot_min_amount_limit
    global slot_max_amt_temp
    global slot_max_amt
    import math
    
    slot_btn = []
    slot_max_amt = float(slot_max_amt)
    slot_max_amt = slot_max_amt - (slot_max_amt%10)
    slot_max_amt = str(slot_max_amt)
    slot_max_amt = str(math.floor(float(slot_max_amt)))
    slot_max_amt_temp = customize_amount(slot_max_amt).split('.')[0]
    slot_min_amount_limit_temp_val = (customize_amount(slot_min_amount_limit)).replace(",","")
    slot_btn = [
        {
            "title": "AED " + slot_max_amt_temp,
            "payload": slot_max_amt,
            "type":"payload"
       
        },
        {
            "title": "Cancel",
            "payload": "cancel",
            "type":"payload"
        },
        ]
