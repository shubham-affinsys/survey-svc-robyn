def run():
    global slot_bypass_internal_data_view
    global slot_bypass_cif_from_mobile
    global slot_etb_did_subscription
    global slot_final_status
    global slot_rmn
    global slot_ask_rmn
    global channel_code
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global channel_code
    global slot_rmn
    global channel_id
    global slot_rmn
    global channel_id
    global channel_code
    global slot_rmn
    global slot_ask_rmn
    global slot_rmn
    global channel_id
    slot_bypass_internal_data_view = False
    slot_bypass_cif_from_mobile = False
    
    
    slot_etb_did_subscription = None
    
    # This is for a bug from older version
    slot_final_status = None
    slot_rmn = ""
    slot_ask_rmn = "no"
    #print(f'channel_code: {channel_code}')
    #print(f'channel_id: {channel_id}')
    if channel_code == 'whatsappt':
        slot_rmn = channel_id.replace('whatsapp:', '')
    elif channel_code == 'whatsappk':
        slot_rmn = channel_id
    elif channel_code == 'whatsapprcm':
        slot_rmn = f'+{channel_id}'
    else:
        slot_ask_rmn = "yes"
        
        
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
