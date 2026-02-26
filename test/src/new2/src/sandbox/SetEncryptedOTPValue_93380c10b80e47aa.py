def run():
    global otp_input
    global slot_encrypted_otp
    global slot_facematch_done
    global slot_affordability_done
    global slot_contract_done
    global slot_encrypted_otp
    entered_otp=otp_input
    from com.company.Main import return_enc_otp
    pubkey = get_from_url(DPA_PUBLIC_KEY,"key")
    slot_encrypted_otp = str(return_enc_otp(entered_otp,pubkey))
    
    slot_facematch_done = ""
    slot_affordability_done = ""
    slot_contract_done = ""
    
    
    print("slot_encrypted_otp =====>",slot_encrypted_otp)
    
    
