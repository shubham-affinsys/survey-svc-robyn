def run():
    global slot_reinput
    global slot_user_input
    global slot_user_input
    global slot_loan_purpose
    global slot_user_input
    global slot_reinput
    global slot_user_input
    slot_reinput = "yes"
    if slot_user_input.lower() == "_travel":
        slot_user_input = "TRAVEL"
    if slot_user_input in ["TRAVEL","_TRAVEL","travel","EDUC","EDUCATION","education","HOMEIMPR","HOME IMPROVEMENT","home improvement", "FAMILYM","FAMILY MAINTENANCE","family maintenance","SAVING","saving","MEDICAL","medical","WEDDINGR","WEDDING REQUIREMENTS","wedding requirements"]:
        slot_loan_purpose = slot_user_input
        # print("user entered valid input.. proceed to set the offer..")
        slot_reinput = "no"
    else:
        # print("invalid input... ask again..")
        pass
    
    
    
