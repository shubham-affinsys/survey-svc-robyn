def run():
    global slot_abort
    global slot_abort
    global slot_avg_WagesPaidDomesticWorkers
    global slot_min_WagesPaidDomesticWorkers
    global slot_NoDomesticWorkerEmployed
    global slot_user_input
    global slot_logo_one
    global slot_logo_two
    global slot_logo_three
    global slot_logo_four
    global slot_user_input
    global slot_avg_WagesPaidDomesticWorkers
    global slot_user_input
    global slot_min_WagesPaidDomesticWorkers
    # slot_domestic_worker_employed=""
    slot_abort=""
    
    
    slot_abort="no"
    slot_avg_WagesPaidDomesticWorkers=int(float(slot_user_input)*float(slot_avg_WagesPaidDomesticWorkers))
    slot_min_WagesPaidDomesticWorkers=int(float(slot_user_input)*float(slot_min_WagesPaidDomesticWorkers))
    slot_NoDomesticWorkerEmployed = slot_user_input
    
    
    slot_logo_one = MINIO_URL_INTERNAL+"/files/picsum_assets/food_housing.png"
    slot_logo_two = MINIO_URL_INTERNAL+"/files/picsum_assets/education.png"
    slot_logo_three = MINIO_URL_INTERNAL+"/files/picsum_assets/health_insurance.png"
    slot_logo_four = MINIO_URL_INTERNAL+"/files/picsum_assets/other_expenses.png"
    
    
    
    
        
        
        
