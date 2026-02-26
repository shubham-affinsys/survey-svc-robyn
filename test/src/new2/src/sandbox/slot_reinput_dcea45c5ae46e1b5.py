def run():
    global slot_reinput
    global slot_reinput
    global slot_nin_input
    global slot_exchange_name
    slot_reinput = "yes"
    
    exchange_length = {
        "adx":15,
        "dfm":10
    }
    
    if len(str(slot_nin_input)) == exchange_length[slot_exchange_name.lower()]:
        slot_reinput = "no"
