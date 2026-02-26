def run():
    global slot_cif
    global slot_user_name
    global slot_kyc_type
    global slot_login
    slot_cif = is_authenticated_response.get('cif')
    slot_user_name = is_authenticated_response.get('username')
    slot_kyc_type = is_authenticated_response.get('kyc_level')
    slot_login = "yes"
    # if slot_rmn:
    #     if slot_rmn.startswith('+'):
    #         slot_user_rmn = slot_rmn
    #         slot_rmn = slot_rmn[1:]
