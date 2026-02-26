def run():
    global slot_ask_rmn
    global channel_code
    global slot_rmn
    global channel_code
    global slot_rmn
    global channel_id
    global channel_id
    global channel_code
    global slot_rmn
    global slot_ask_rmn
    global channel_id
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
