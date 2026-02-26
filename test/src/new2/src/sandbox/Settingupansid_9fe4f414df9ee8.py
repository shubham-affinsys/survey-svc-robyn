def run():
    global slot_text
    global slot_second_ans_id
    global slot_second_ans_id
    global slot_num
    global slot_text
    global slot_second_ans_id
    global slot_second_ans_id
    global slot_num
    global slot_text
    global slot_second_ans_id
    global slot_num
    global slot_text
    global slot_second_ans_id
    global slot_num
    global slot_text
    global slot_second_ans_id
    global slot_text
    global slot_second_ans_id
    global CSAT_MAPPING
    slot_text = ""
    slot_second_ans_id = ""
    
    CSAT_MAPPING_d = CSAT_MAPPING.split(",")
    
    if slot_num == 5:
        slot_text = "Extremely Unsatisfied"
        slot_second_ans_id = CSAT_MAPPING_d[0]
    elif slot_num == 4:
        slot_text = "Unsatisfied"
        slot_second_ans_id = CSAT_MAPPING_d[1]
    elif slot_num == 3:
        slot_text = "Neutral"
        slot_second_ans_id = CSAT_MAPPING_d[2]
    elif slot_num == 2:
        slot_text = "Satisfied"
        slot_second_ans_id = CSAT_MAPPING_d[3]
    else:
        slot_text = "Extremely Satisfied"
        slot_second_ans_id = CSAT_MAPPING_d[4]   
        
    slot_second_ans_id = int(slot_second_ans_id)    
