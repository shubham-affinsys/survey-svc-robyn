def run():
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    global slot_user_data
    slot_user_data["is_subscribed"] = True
    slot_user_data["tnc_accepted"] = True
    # print("slot_user_data", slot_user_data)
    
    try:
        del slot_user_data["detail"]
    except:
        pass
    
    slot_user_data = json.dumps(slot_user_data)
