def run():
    global slot_abort
    global slot_msg
    global slot_salary_list
    global slot_salary_account_number
    global slot_salary
    global slot_payroll_service_res
    global slot_abort
    global slot_txn_log_to_producer
    global slot_ll_customer_type
    global slot_ll_customer_type
    global slot_salary_account_number
    global slot_salary_account_number
    global slot_ll_customer_type
    global slot_salary_list
    from datetime import datetime, timedelta
    response_dict = xml_to_dict(slot_payroll_service_res)
    slot_abort = "yes"
    slot_msg = ""
    slot_salary_list = []
    slot_salary_account_number = ""
    slot_salary = ""
    if get_value_of(response_dict,"StatusCode") == "S-000":
        slot_abort = "no"
        temp = get_value_of(response_dict, "SalaryEnquiry") if type(get_value_of(response_dict, "SalaryEnquiry")) == list else [get_value_of(response_dict, "SalaryEnquiry")] 
        if temp[0]["TransactionCode"] != "NSTL":
            slot_ll_customer_type = "stl"
            last_three_months = []
            today = datetime.today()
            for i in range(4):
                month = today.month - i
                year = today.year
                if month <= 0:
                    month += 12
                    year -= 1
                month_name = datetime(year, month, 1).strftime("%b-%Y").upper()  # Format as 'MMM-YYYY'
                last_three_months.append(month_name)
            current_month = last_three_months[0]
            salary_months_from_service = []
            for x in temp:
                salary_months_from_service.append(x["TransactionDate"][3:].upper())
                slot_salary_account_number = x.get("AccountNumber")
            if current_month in salary_months_from_service:
                last_three_months = last_three_months[:3]
            else:
                last_three_months = last_three_months[1:]
            for x in temp:
                if x["TransactionDate"][3:].upper() in last_three_months and x.get("TransactionCode")=="SLY":
                    slot_salary_list.append(float(x.get("FcyAmount")))
                    slot_salary_account_number = x.get("AccountNumber")
        else:
            slot_ll_customer_type = "non_stl"
    
        logging.debug(f"slot_ll_customer_type --> {slot_ll_customer_type}")
    
    else:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Customer Payroll API Invalid Response")
