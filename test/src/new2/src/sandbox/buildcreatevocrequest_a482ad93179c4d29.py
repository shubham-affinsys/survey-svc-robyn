def run():
    global slot_create_response_request
    global slot_create_voc_request
    global slot_custom1
    global slot_qone_rating_display
    global slot_qone_rating
    global slot_qone_reason
    global slot_qtwo_rating_display
    global slot_qtwo_reasons_display
    global slot_qtwo_remarks
    global get_question_api_res
    global slot_create_voc_request
    
    relevant_slots = {
        "flow_name": slot_custom1,
        "csat_rating_display":slot_qone_rating_display,
        "csat_rating": slot_qone_rating,
        "csat_reason": slot_qone_reason,
        "nps_rating":slot_qtwo_rating_display,
        "nps_reason":slot_qtwo_reasons_display,
        "nps_remarks":slot_qtwo_remarks
    }
    slot_create_response_request = slot_create_voc_request = create_survey_response_request(
        get_question_api_res, relevant_slots
    )
    print("palyoad ------- > ", slot_create_voc_request)
    
