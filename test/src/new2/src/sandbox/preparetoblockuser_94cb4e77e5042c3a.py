def run():
    global slot_user_data
    global slot_user_data
    global slot_user_data
    from datetime import datetime
    slot_user_data['last_survey_done_on'] = int(datetime.now().timestamp())
    slot_user_data = json.dumps(slot_user_data)
