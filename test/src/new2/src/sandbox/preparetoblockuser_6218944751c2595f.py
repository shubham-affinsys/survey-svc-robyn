def run():
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    import time
    slot_user_data['is_suspended'] = True
    slot_user_data['suspended_timestamp'] = time.time()
    
    slot_user_data = json.dumps(slot_user_data)
