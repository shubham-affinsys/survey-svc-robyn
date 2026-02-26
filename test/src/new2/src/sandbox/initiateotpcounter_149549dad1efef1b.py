def run():
    global slot_otp_counter
    global slot_masked_phone_number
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
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
        
    slot_otp_counter = 0
    slot_masked_phone_number = f'{slot_rmn[:-7]}XXXXX{slot_rmn[-2:]}'
    #print(f'masked phone number: {slot_masked_phone_number}')
