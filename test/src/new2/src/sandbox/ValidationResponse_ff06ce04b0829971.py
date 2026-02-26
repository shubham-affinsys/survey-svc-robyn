def run():
    global slot_abort
    global slot_msg
    global slot_salary_list
    global slot_salary
    global slot_temp_salary_dict
    global slot_temp_aa_last_month_salary
    global slot_Bypass_min_affordability_in_froms
    global slot_affordability_res
    global slot_affordability_res
    global slot_abort
    global slot_proceed_form_status
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_abort
    global slot_proceed_form_status
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_abort
    global slot_proceed_form_status
    global slot_statuscode
    if slot_Bypass_min_affordability_in_froms == "yes":
        slot_affordability_res="""<GetAffordabilityDetailsResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAffordabilityDetails" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAffordabilityDetails" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
       <MessageResponseHeader>
          <ns0:ServiceId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6326</ns0:ServiceId>
          <ns0:ServiceRequestorId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns0:ServiceRequestorId>
          <ns0:ServiceProviderId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns0:ServiceProviderId>
          <ns0:RequestID xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWWE206A2103F7F4</ns0:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <ns0:TimeStamp xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20231113155701</ns0:TimeStamp>
          <ns0:RequestLifeCycleStage xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns0:RequestLifeCycleStage>
          <ns0:MessageStatus xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns0:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <CustomerAffordabilityComputeResponse>
             <CustomerAffordabilityExpenses>
                <XRefNo>CCMB4C71B965A6A4</XRefNo>
                <FinnOneAPSID>10005046</FinnOneAPSID>
                <StatusCode>S-000</StatusCode>
                <StatusDescription>Success</StatusDescription>
                <MonthlyLivingExpenses>5486</MonthlyLivingExpenses>
                <AffordabilityAssessment>Affordable</AffordabilityAssessment>
                <DisposableIncomeExpenses>4153.996</DisposableIncomeExpenses>
             </CustomerAffordabilityExpenses>
             <CustomerExpensesMinThreshold>
                <MonthlyFoodExpenses/>
                <AvgHealthcareExpenses/>
                <TravelExpenses/>
                <InsuranceTakafulExpenses/>
                <UtilityInternetMobileCosts/>
                <OthersExpectedExpenses/>
                <MiscellaneousExpenses/>
                <HousingRentExpenses/>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers/>
                <AverageEducationExpenses/>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices/>
             </CustomerExpensesMinThreshold>
             <CustomerExpensesAvgThreshold>
                <MonthlyFoodExpenses/>
                <AvgHealthcareExpenses/>
                <TravelExpenses/>
                <InsuranceTakafulExpenses/>
                <UtilityInternetMobileCosts/>
                <OthersExpectedExpenses/>
                <MiscellaneousExpenses/>
                <HousingRentExpenses/>
                <PropertyTaxes/>
                    <WagesPaidDomesticWorkers/>
                    <AverageEducationExpenses/>
                    <ChildSpousalExpenses/>
                    <CostMaintenanceServices/>
                 </CustomerExpensesAvgThreshold>
              </CustomerAffordabilityComputeResponse>
           </MessageResponseBody>
        </GetAffordabilityDetailsResponse>"""
    
    
    response_dict = xml_to_dict(slot_affordability_res)
    slot_abort = "yes"
    slot_msg = ""
    
    slot_salary_list = []
    slot_salary = ""
    from datetime import datetime
    slot_temp_salary_dict = {}
    slot_temp_aa_last_month_salary = ""
    
    if get_value_of(response_dict,"StatusCode") == "S-000":
        temp = get_value_of(response_dict,"AffordabilityAssessment")
        if temp=="Non-Affordable":
            slot_abort="non affordable"
            slot_proceed_form_status="non affordable"
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","User Is Not Affordable")
        elif temp=="Affordable":
            slot_abort="affordable"
            slot_proceed_form_status="affordable"
     
    else:
        slot_abort = "yes"
        slot_proceed_form_status = "service_invalid_response"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_dict,"StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Affordability API Invalid Response StatusCode - {slot_statuscode}")
