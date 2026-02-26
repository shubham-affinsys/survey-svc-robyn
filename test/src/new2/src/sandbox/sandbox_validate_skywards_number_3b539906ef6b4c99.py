def run():
    global slot_re_input
    global slot_skywards_number
    global slot_skywards_number
    global slot_re_input
    global slot_skywards_number
    global slot_skywards_number
    global slot_skywards_number
    global slot_skywards_number
    # def validate_ek_number(eknumber):
    #     eknumber = eknumber.upper()
    #     if len(eknumber) == 11 and eknumber[:2] == "EK" and is_int(eknumber[2:]) and int(eknumber[2:10])%7 == int(eknumber[-1]):
    #         return "00" + eknumber[2:]
    #     else:
    #         return "invalid_eknumber"
    
    def validate_ek_number(eknumber):
        eknumber = eknumber.upper()
        if len(eknumber) in [9, 10, 11] and is_int(eknumber) and int(eknumber[:-1])%7 == int(eknumber[-1]):
            return eknumber
        else:
            return "invalid_eknumber"
    
    
    slot_re_input = "no"
    
    if slot_skywards_number in ["i_dont_know","later", "i dont know"]:
        slot_skywards_number = ""
    elif validate_ek_number(slot_skywards_number) == "invalid_eknumber":
        slot_re_input = "yes"
    else:
        slot_skywards_number = validate_ek_number(slot_skywards_number)
        print(slot_skywards_number)
