def run():
    global slot_num1
    global slot_first_ans_id
    global slot_num1
    global slot_num1
    global slot_first_ans_id
    global slot_num1
    global slot_num1
    global slot_num1
    global slot_first_ans_id
    global slot_num1
    global slot_first_ans_id
    global get_question_api_res
    
    slot_num1 = slot_num1+1
    
    slot_first_ans_id = ""
    
    for x in get_question_api_res["response"][1]["answers"]:
        if slot_num1 == x["orderNumber"]:
               slot_first_ans_id = x["answerID"] 
    
    
    
    slot_num1 = slot_num1-1
    slot_num1 = str(slot_num1)
    slot_first_ans_id = int(slot_first_ans_id)
