def run():
    global api_status_code
    global slot_final_status
    # print("api status code ==> ", api_status_code)
    if api_status_code == 200:
        # print("submit_offers_choice_response ===> ", slot_submit_offers_choice_response)
        slot_final_status = "Success"
    else:
        # print("final submission failed...")
        pass
