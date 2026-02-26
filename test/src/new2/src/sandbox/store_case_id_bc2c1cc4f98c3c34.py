def run():
    global channel_id
    global slot_create_case_id
    global slot_loan_details
    from datetime import datetime,timedelta
    save_sr_case(
        channel_id,
        "finance_personal_early_settlement",
        "1208",
        str(slot_create_case_id),
        "open",
        attributes = {
            "loan_account_number":str(slot_loan_details["acc_num"])
        }
    )
    
