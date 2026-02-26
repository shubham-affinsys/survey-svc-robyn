def run():
    global slot_reinput
    global slot_reinput
    global slot_location
    global slot_location
    slot_reinput = "yes"
    try:
        float(slot_location.split(",")[0])
        float(slot_location.split(",")[1])
        slot_reinput = "no"
    except:
        pass
