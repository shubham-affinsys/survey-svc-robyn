def run():
    global channel_id
    global slot_afes_transaction_code
    global slot_create_case_id
    global slot_loan_details
    from datetime import datetime,timedelta
    save_sr_case(
        channel_id,
        "finance_auto_early_settlement",
        str(slot_afes_transaction_code),
        str(slot_create_case_id),
        "open",
        attributes = {
            "loan_account_number":str(slot_loan_details["acc_num"])
        }
    )
    
