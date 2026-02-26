def run():
    global slot_avg_AverageEducationExpenses
    global slot_min_AverageEducationExpenses
    global slot_NoOfDependents
    global slot_domestic_worker_employed
    global slot_NoDomesticWorkerEmployed
    global slot_lowest_salary
    global slot_salary
    global slot_accommodation
    global slot_abort
    global slot_abort
    global slot_avg_WagesPaidDomesticWorkers
    global slot_min_WagesPaidDomesticWorkers
    global slot_logo_one
    global slot_logo_two
    global slot_logo_three
    global slot_logo_four
    global slot_NoDomesticWorkerEmployed
    global slot_domestic_worker_employed
    global slot_NoDomesticWorkerEmployed
    global slot_min_WagesPaidDomesticWorkers
    global slot_avg_WagesPaidDomesticWorkers
    global slot_accommodation
    global slot_avg_HousingRentExpenses
    global slot_min_HousingRentExpenses
    global slot_no_child
    global slot_salary
    global slot_accommodation
    global slot_no_child
    global slot_avg_AverageEducationExpenses_ser
    global slot_no_child
    global slot_min_AverageEducationExpenses_ser
    global slot_accommodation
    global slot_NoDomesticWorkerEmployed
    global slot_avg_WagesPaidDomesticWorkers
    global slot_NoDomesticWorkerEmployed
    global slot_min_WagesPaidDomesticWorkers
    print("within calculae avg education expense sandbox")
    print("slot_NoDomesticWorkerEmployed --> ", slot_NoDomesticWorkerEmployed)
    slot_avg_AverageEducationExpenses=int(float(slot_no_child)*float(slot_avg_AverageEducationExpenses_ser))
    slot_min_AverageEducationExpenses=int(float(slot_no_child)*float(slot_min_AverageEducationExpenses_ser))
    slot_NoOfDependents=1+int(slot_no_child)
    
    slot_domestic_worker_employed = slot_NoDomesticWorkerEmployed
    
    if float(slot_salary)<10000.0:
        slot_domestic_worker_employed="0"
        slot_NoDomesticWorkerEmployed = "0"
        slot_min_WagesPaidDomesticWorkers = "0"
        slot_avg_WagesPaidDomesticWorkers = "0"
    
    
    print("checking accomodation...")
    print("slot_accommodation --> ", slot_accommodation)
    slot_lowest_salary=slot_salary
    if slot_accommodation.lower() !="rent":
        slot_avg_HousingRentExpenses=0
        slot_min_HousingRentExpenses=0
        
    
    slot_accommodation = slot_accommodation.upper()
    
    
    # slot_domestic_worker_employed=""
    slot_abort=""
    
    print("setting slots for picsum image generation...")
    slot_abort="no"
    slot_avg_WagesPaidDomesticWorkers=int(float(slot_NoDomesticWorkerEmployed)*float(slot_avg_WagesPaidDomesticWorkers))
    slot_min_WagesPaidDomesticWorkers=int(float(slot_NoDomesticWorkerEmployed)*float(slot_min_WagesPaidDomesticWorkers))
    
    
    slot_logo_one = MINIO_URL_INTERNAL+"/files/picsum_assets/food_housing.png"
    slot_logo_two = MINIO_URL_INTERNAL+"/files/picsum_assets/education.png"
    slot_logo_three = MINIO_URL_INTERNAL+"/files/picsum_assets/health_insurance.png"
    slot_logo_four = MINIO_URL_INTERNAL+"/files/picsum_assets/other_expenses.png"
