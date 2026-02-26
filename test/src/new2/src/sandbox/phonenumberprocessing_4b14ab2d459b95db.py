def run():
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    elif "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
    else:
        slot_rmn = slot_rmn.replace("+","")
