def run():
    global slot_question_text
    global slot_question_id
    global slot_first_ques
    global slot_second_ques
    global slot_first_q_id
    global slot_second_q_id
    global get_question_api_res
    global slot_question_text
    global slot_question_text
    global slot_question_id
    global slot_question_id
    global slot_question_text
    global slot_question_id
    
    
    
    slot_question_text = []
    slot_question_id = []
    
    
    for x in get_question_api_res["response"]:
        slot_question_text.append(x["text"])
        slot_question_id.append(x["questionID"])
        
        
    
    slot_first_ques = slot_question_text[1]
    slot_second_ques = slot_question_text[0]
    slot_first_q_id = slot_question_id[1]
    slot_second_q_id = slot_question_id[0]
