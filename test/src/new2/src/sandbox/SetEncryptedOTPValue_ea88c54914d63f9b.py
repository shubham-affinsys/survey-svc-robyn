def run():
    global otp_input
    global slot_encrypted_otp
    global otp_input
    global slot_encrypted_otp
    entered_otp=otp_input
    print("entered_otp ====>",otp_input)
    from com.company.Main import return_enc_otp
    pubkey = get_from_url(DPA_PUBLIC_KEY,"key")
    slot_encrypted_otp = str(return_enc_otp(entered_otp,pubkey))
    
    
    print("slot_encrypted_otp =====>",slot_encrypted_otp)
