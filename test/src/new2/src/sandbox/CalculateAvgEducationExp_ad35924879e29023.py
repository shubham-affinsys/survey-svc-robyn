def run():
    global slot_no_child
    global slot_user_input
    global slot_avg_AverageEducationExpenses
    global slot_min_AverageEducationExpenses
    global slot_NoOfDependents
    global slot_domestic_worker_employed
    global slot_abort
    global slot_domestic_worker_employed
    global slot_NoDomesticWorkerEmployed
    global slot_user_input
    global slot_min_WagesPaidDomesticWorkers
    global slot_avg_WagesPaidDomesticWorkers
    global slot_user_input
    global slot_lowest_salary
    global slot_no_child
    global slot_avg_AverageEducationExpenses
    global slot_no_child
    global slot_min_AverageEducationExpenses
    slot_no_child=slot_user_input
    slot_avg_AverageEducationExpenses=int(float(slot_no_child)*float(slot_avg_AverageEducationExpenses))
    slot_min_AverageEducationExpenses=int(float(slot_no_child)*float(slot_min_AverageEducationExpenses))
    slot_NoOfDependents=1+int(slot_user_input)
    
    slot_domestic_worker_employed = ""
    
    if float(slot_lowest_salary)<10000.0:
        slot_abort="pass"
        slot_domestic_worker_employed="0"
        slot_NoDomesticWorkerEmployed = "0"
        slot_user_input = 0
        slot_min_WagesPaidDomesticWorkers = "0"
        slot_avg_WagesPaidDomesticWorkers = "0"
    
