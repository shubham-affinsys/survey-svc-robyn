def run():
    global slot_reinput
    global slot_afes_prefered_payment
    global slot_reinput
    global slot_afes_prefered_payment_list
    slot_reinput = "yes"
    if slot_afes_prefered_payment in [i.get("payload") for i in slot_afes_prefered_payment_list]:
        slot_reinput = "no"
