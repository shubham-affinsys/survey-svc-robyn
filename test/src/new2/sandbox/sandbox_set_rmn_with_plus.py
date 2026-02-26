def run():
    global slot_user_rmn
    global slot_user_rmn
    rmn = str(slot_user_rmn)
    
    length = len(rmn)
    
    if length == 10 and rmn[0] != '+':
        rmn = f"+{rmn}"
    elif length == 12 and rmn[0] != '+':
        rmn = f"+{rmn}"
    
    slot_user_rmn = rmn
