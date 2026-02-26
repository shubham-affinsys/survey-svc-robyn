def run():
    global slot_sia_initiation_text
    global slot_sia_initiation_text
    global slot_sia_initiation_channel
    global slot_bypass_offer
    global slot_bypass_review
    global slot_bypass_confirmation
    global slot_bypass_contract_confirmation
    global slot_1425_EventID
    global slot_rmn_contry_code
    global channel_id
    global slot_1425_ServiceID
    global slot_1425_TransactionType
    global slot_1425_productcode
    global slot_1425_producttype
    global slot_sia_initiation_text
    global slot_abort_sia
    global slot_sia_initiation_text
    global slot_sia_initiation_channel
    global slot_abort_sia
    global slot_sia_initiation_text
    global slot_sia_initiation_text
    slot_sia_initiation_text = original_message
    
    slot_sia_initiation_text = " ".join(slot_sia_initiation_text.split()).lower()
    
    slot_sia_initiation_channel = "DPA"
    
    if slot_sia_initiation_text == "get flexisalary":
        slot_sia_initiation_channel = "ATM"
    
    # elif slot_sia_initiation_text == "sia atm qr":
    #     slot_sia_initiation_channel = "ATM QR Code"
        
        
        
    slot_bypass_offer = "yes"
    slot_bypass_review = "yes"
    slot_bypass_confirmation = "no"
    slot_bypass_contract_confirmation = "no"
    
    # 1425 Service Hardcoded fields
    
    slot_1425_EventID = "100036"
    
    slot_rmn_contry_code = channel_id
    slot_1425_ServiceID = "1414"
    slot_1425_TransactionType = "Salary in Advance "
    
    slot_1425_productcode = "PREAPPROVED"
    slot_1425_producttype = "SIA"
    # slot_1425_Remarks
    
    slot_sia_initiation_text = original_message.lower()
    words_in_user_input = set(slot_sia_initiation_text.split(" "))
    negative_lookup = set("advance,adv,sia,overdraft,getsia,availsia,qad".split(","))
    
    slot_abort_sia = "no"
    
    if words_in_user_input.intersection(negative_lookup):
        slot_abort_sia = "yes"
