def run():
    global slot_user_data
    global bb_db_res
    global slot_user_name
    global slot_user_data
    global slot_user_data
    global slot_user_data
    import json
    slot_user_data = bb_db_res
    #slot_user_name = slot_user_name.title()
    slot_user_data['alias'] = slot_user_name
    #print("user name",slot_user_name)
    slot_user_data = json.dumps(slot_user_data)
