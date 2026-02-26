def run():
    global slot_user_data
    global bb_db_res
    global slot_trigger_survey
    global bb_db_res
    global slot_trigger_survey
    global slot_trigger_survey
    global slot_trigger_survey
    global bb_db_res
    slot_user_data = bb_db_res
    slot_trigger_survey = "no"
    if "last_survey_done_on" in bb_db_res:
        if int(datetime.now().timestamp()) > bb_db_res["last_survey_done_on"] + int(float(VOC_COOLOFF_TIME) * 60 * 60):
            slot_trigger_survey = "yes"
        else:
            pass
    else:
        slot_trigger_survey = "yes"
        
    print(f"slot_trigger_survey ---> {slot_trigger_survey}")
    
    
