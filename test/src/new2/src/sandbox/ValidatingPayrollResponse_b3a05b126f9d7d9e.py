def run():
    global slot_abort
    global slot_msg
    global slot_salary_list
    global slot_salary
    global slot_temp_salary_dict
    global slot_temp_aa_last_month_salary
    global slot_payroll_service_res
    global slot_abort
    global slot_temp_salary_dict
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_temp_aa_last_month_salary
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_temp_salary_dict
    global slot_salary_list
    global channel_id
    global slot_temp_salary_dict
    global slot_statuscode
    global slot_salary_list
    global slot_temp_salary_dict
    """slot_payroll_service_res =<GetCustomerPayrollStatusResponse
        xmlns:ns137="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerPayrollStatus"
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Customer/V1/CustomerInformation/GetCustomerPayrollStatus">
        <ns137:MessageResponseBody>
            <ns137:GetCustomerPayrollStatusDetails>
                <ns137:XRef>MBA0000000589356</ns137:XRef>
                <ns137:ServiceCode/>
                <ns137:StatusCode>S-000</ns137:StatusCode>
                <ns137:Language>ENG</ns137:Language>
                <ns137:SalaryEnquiry>
                    <ns137:Employer>247</ns137:Employer>
                    <ns137:CompanyName>GECO</ns137:CompanyName>
                    <ns137:AccountBranch>024</ns137:AccountBranch>
                    <ns137:AccountNumber>024580000334201</ns137:AccountNumber>
                    <ns137:AccountCCY>AED</ns137:AccountCCY>
                    <ns137:TransactionReferenceNumber>001SALY222220001</ns137:TransactionReferenceNumber>
                    <ns137:EventSRNo>1</ns137:EventSRNo>
                    <ns137:Event>INIT</ns137:Event>
                    <ns137:AmountTag>TXN_AMT</ns137:AmountTag>
                    <ns137:TransactionDate>09-JAN-2023</ns137:TransactionDate>
                    <ns137:ValueDate>09-JAN-2023</ns137:ValueDate>
                    <ns137:FcyAmount>6000</ns137:FcyAmount>
                    <ns137:DRCRIndicator>C</ns137:DRCRIndicator>
                    <ns137:ExchangeRate>1</ns137:ExchangeRate>
                    <ns137:TransactionCode>SLY</ns137:TransactionCode>
                    <ns137:TransactionDescription>SALARY</ns137:TransactionDescription>
                    <ns137:Payroll>N</ns137:Payroll>
                </ns137:SalaryEnquiry>
                <ns137:SalaryEnquiry>
                    <ns137:Employer>247</ns137:Employer>
                    <ns137:CompanyName>GECO</ns137:CompanyName>
                    <ns137:AccountBranch>024</ns137:AccountBranch>
                    <ns137:AccountNumber>024580000334201</ns137:AccountNumber>
                    <ns137:AccountCCY>AED</ns137:AccountCCY>
                    <ns137:TransactionReferenceNumber>001SALY222220001</ns137:TransactionReferenceNumber>
                    <ns137:EventSRNo>1</ns137:EventSRNo>
                    <ns137:Event>INIT</ns137:Event>
                    <ns137:AmountTag>TXN_AMT</ns137:AmountTag>
                    <ns137:TransactionDate>08-FEB-2023</ns137:TransactionDate>
                    <ns137:ValueDate>08-FEB-2023</ns137:ValueDate>
                    <ns137:FcyAmount>15000</ns137:FcyAmount>
                    <ns137:DRCRIndicator>C</ns137:DRCRIndicator>
                    <ns137:ExchangeRate>1</ns137:ExchangeRate>
                    <ns137:TransactionCode>SLY</ns137:TransactionCode>
                    <ns137:TransactionDescription>SALARY</ns137:TransactionDescription>
                    <ns137:Payroll>N</ns137:Payroll>
                </ns137:SalaryEnquiry>
                <ns137:SalaryEnquiry>
                    <ns137:Employer>247</ns137:Employer>
                    <ns137:CompanyName>GECO</ns137:CompanyName>
                    <ns137:AccountBranch>024</ns137:AccountBranch>
                    <ns137:AccountNumber>024580000334201</ns137:AccountNumber>
                    <ns137:AccountCCY>AED</ns137:AccountCCY>
                    <ns137:TransactionReferenceNumber>001SALY222220001</ns137:TransactionReferenceNumber>
                    <ns137:EventSRNo>1</ns137:EventSRNo>
                    <ns137:Event>INIT</ns137:Event>
                    <ns137:AmountTag>TXN_AMT</ns137:AmountTag>
                    <ns137:TransactionDate>10-MAR-2023</ns137:TransactionDate>
                    <ns137:ValueDate>10-MAR-2023</ns137:ValueDate>
                    <ns137:FcyAmount>9500</ns137:FcyAmount>
                    <ns137:DRCRIndicator>C</ns137:DRCRIndicator>
                    <ns137:ExchangeRate>1</ns137:ExchangeRate>
                    <ns137:TransactionCode>SLY</ns137:TransactionCode>
                    <ns137:TransactionDescription>SALARY</ns137:TransactionDescription>
                    <ns137:Payroll>N</ns137:Payroll>
                </ns137:SalaryEnquiry>
                <ns137:ProductConfigs>
                    <ns137:ConfigDetail>
                        <ns137:producttype/>
                        <ns137:productcategory/>
                        <ns137:code/>
                        <ns137:description/>
                        <ns137:productcode/>
                        <ns137:productdesc/>
                        <ns137:segment_type/>
                        <ns137:scheme_type/>
                        <ns137:lowerlimit/>
                        <ns137:upperlimit/>
                        <ns137:rfield1/>
                        <ns137:rfield2/>
                        <ns137:rfield3/>
                        <ns137:rfield4/>
                        <ns137:rfield5/>
                    </ns137:ConfigDetail>
                </ns137:ProductConfigs>
            </ns137:GetCustomerPayrollStatusDetails>
        </ns137:MessageResponseBody>
    </GetCustomerPayrollStatusResponse>"""
    
    
    
    response_dict = xml_to_dict(slot_payroll_service_res)
    slot_abort = "yes"
    slot_msg = ""
    slot_salary_list = []
    slot_salary = ""
    from datetime import datetime
    slot_temp_salary_dict = {}
    slot_temp_aa_last_month_salary = ""
    
    if get_value_of(response_dict,"StatusCode") == "S-000":
        slot_abort = "no"
        temp = get_value_of(response_dict, "SalaryEnquiry") if type(get_value_of(response_dict, "SalaryEnquiry")) == list else [get_value_of(response_dict, "SalaryEnquiry")] 
        #print("temp",temp)  
        for x in temp:
            if x.get("TransactionCode")=="SLY":
                slot_salary_list.append(float(x.get("FcyAmount")))
                slot_temp_salary_dict[x.get("TransactionDate")] = x.get("FcyAmount")
        if slot_temp_salary_dict:
            sal_dates = [datetime.strptime(ts, "%d-%b-%Y") for ts in slot_temp_salary_dict.keys()]
            sal_dates.sort()
            sorteddates = [datetime.strftime(ts, "%d-%b-%Y") for ts in sal_dates]
            slot_temp_aa_last_month_salary = slot_temp_salary_dict[sorteddates[-1].upper()]
        if len(slot_salary_list) < 3:
            slot_abort ="yes"
            slot_msg = "Unable to fetch last 3 month salary details"
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Three Months Salary Data Not Available")
     
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_dict,"StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Get Customer Payroll API Invalid Response StatusCode - {slot_statuscode}")
