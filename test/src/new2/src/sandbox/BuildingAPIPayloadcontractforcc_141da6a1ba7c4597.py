def run():
    global slot_contract_date
    global slot_sale_date
    global slot_first_ins_date
    global slot_cheque_required
    global slot_6329_UAEResidentSince
    global slot_temp_contract_tenor
    global slot_temp_quantity
    global slot_temp_monthly_quantity
    global slot_temp_price
    global slot_temp_price
    global slot_temp_price
    global slot_temp_price_in_words
    global slot_temp_quantity
    global slot_temp_monthly_quantity
    global slot_contract_completion_request
    global slot_temp_price
    global slot_limit_modified
    global slot_temp_contract_tenor
    global slot_temp_quantity
    global slot_temp_monthly_quantity
    global slot_temp_price
    global slot_temp_price
    global slot_temp_price
    global slot_temp_price_in_words
    global slot_is_ek_skywards_card
    global slot_skywards_number
    global slot_country
    global slot_cheque_required
    global slot_LoanDetailsContractSummary
    global slot_LoanDetailsContractSummary
    global slot_LoanDetailsContractSummary
    global slot_LoanDetailsContractSummary
    global slot_temp_price
    global slot_LoanDetailsContractSummary
    global slot_OutStandingLimit_modified
    global slot_temp_price
    global slot_temp_quantity
    global slot_temp_monthly_quantity
    global slot_contract_date
    global slot_NationId
    global slot_rmn_contry_code
    global slot_email
    global slot_OldApplicationID
    global slot_FinnOneAPSID
    global slot_user_cif
    global slot_acc_num
    global slot_user_credit_limit
    global slot_AssetValue
    global slot_temp_contract_tenor
    global slot_temp_contract_tenor
    global slot_1420_Reserved1
    global slot_FullName
    global slot_sale_date
    global slot_productcode
    global slot_user_credit_limit
    global slot_name_on_card
    global slot_payment_preferencef
    global slot_skywards_number
    global slot_cheque_required
    global slot_DateOfJoining
    global slot_MonthlySalary
    global slot_employer_name
    global slot_DSA_Account_Number
    global slot_temp_quantity
    global slot_temp_monthly_quantity
    global slot_temp_price
    global slot_temp_price_in_words
    global slot_FullName
    global slot_MonthlySalary
    global slot_correlation_id
    global slot_rmn_contry_code
    global slot_BranchName
    global slot_user_credit_limit
    global slot_1420_Reserved2
    global slot_UAEResidentSince
    global slot_CardResponseData
    global slot_CardResponseData
    global slot_CardResponseData
    global slot_CardResponseData
    global slot_temp_price
    global slot_CardResponseData
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import uuid
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    # slot_correlation_id = str(uuid.uuid4())
    slot_contract_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    slot_sale_date = datetime.now().strftime("%d/%m/%Y")
    slot_first_ins_date = datetime.now().strftime("%d/%m/%Y")
    slot_cheque_required = "Y"
    
    slot_6329_UAEResidentSince = datetime.strptime(slot_UAEResidentSince,"%Y%m%d").strftime("%d/%m/%Y")
    
    slot_temp_contract_tenor = slot_LoanDetailsContractSummary.get("Tenor")
    slot_temp_quantity = slot_LoanDetailsContractSummary.get("CPTY")
    slot_temp_monthly_quantity = slot_LoanDetailsContractSummary.get("TransactionDescription")
    slot_temp_price = slot_LoanDetailsContractSummary.get("Amount")
    slot_temp_price = str(slot_temp_price)
    slot_temp_price = slot_temp_price.replace(",","")
    slot_temp_price_in_words = slot_LoanDetailsContractSummary.get("Currency")
    
    if slot_limit_modified or slot_OutStandingLimit_modified == "yes":
        slot_temp_contract_tenor = slot_CardResponseData.get("LascdTenorCard")
        slot_temp_quantity = slot_CardResponseData.get("LascdTotalQuantity")
        slot_temp_monthly_quantity = slot_CardResponseData.get("LascdMonthlyQuantity")
        slot_temp_price = slot_CardResponseData.get("LascdSalePrice")
        slot_temp_price = str(slot_temp_price)
        slot_temp_price = slot_temp_price.replace(",","")
        slot_temp_price_in_words = slot_CardResponseData.get("LascdSalePriceWords")
    
    slot_temp_quantity = str(float(slot_temp_quantity))
    slot_temp_monthly_quantity = str(float(slot_temp_monthly_quantity))
    
    # if float(slot_temp_quantity)<1:
    #   slot_temp_quantity = "0" + str(slot_temp_quantity)
    
    # if float(slot_temp_monthly_quantity)<1:
    #   slot_temp_monthly_quantity = "0" + str(slot_temp_monthly_quantity)  
       
    
    if slot_is_ek_skywards_card == "no":
        slot_skywards_number = ""
    # slot_amt = customize_amount(slot_amt)
    
    if slot_country == "AE":
        slot_cheque_required = "N"
    
    contract_service = f"""
    <TransactionAlertRequest
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageRequestHeader>
            <ServiceId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6329</ServiceId>
            <ServiceRequestorId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
            <ServiceProviderId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IST</ServiceProviderId>
            <RequestID
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>    
                <TimeStamp
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
                <RequestLifeCycleStage
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
                <MessageStatus
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
                <DigitalSignature/>
            </MessageRequestHeader>
            <MessageRequestBody>
                <entry>
                    <key>Transaction Date</key>
                    <value>{slot_contract_date}</value>
                </entry>
                <entry>
                    <key>Transaction Type</key>
                    <value>CC Pre Approved</value>
                </entry>
                <entry>
                    <key>Product Type</key>
                    <value>CREDIT</value>
                </entry>
                <entry>
                    <key>Emirates ID</key>
                    <value>{slot_NationId}</value>
                </entry>
                <entry>
                    <key>Mobile Number</key>
                    <value>{slot_rmn_contry_code}</value>
                </entry>
                <entry>
                    <key>Email ID</key>
                    <value>{slot_email}</value>
                </entry>
                <entry>
                    <key>Reference Number</key>
                    <value>{slot_OldApplicationID}</value>
                </entry>
                <entry>
                    <key>Application Number</key>
                    <value>{slot_FinnOneAPSID}</value>
                </entry>
                <entry>
                    <key>Customer Number</key>
                    <value>{slot_user_cif}</value>
                </entry>
                <entry>
                    <key>Account Number</key>
                    <value>{slot_acc_num}</value>
                </entry>
                <entry>
                    <key>Purchase Price</key>
                    <value>{slot_user_credit_limit}</value>
                </entry>
                <entry>
                    <key>Sales Price</key>
                    <value>{slot_AssetValue}</value>
                </entry>
                <entry>
                    <key>NBC Sukuk Start Number</key>
                    <value></value>
                </entry>
                <entry>
                    <key>NBC Sukuk End Number</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Processing Fee</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Tenure</key>
                    <value>{slot_temp_contract_tenor}</value>
                </entry>
                <entry>
                    <key>Total Installments</key>
                    <value>{slot_temp_contract_tenor}</value>
                </entry>
                <entry>
                    <key>Installment Payment Frequency</key>
                    <value>Monthly</value>
                </entry>
                <entry>
                    <key>First Installment Amount</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Last Installment Amount</key>
                    <value></value>
                </entry>
                <entry>
                    <key>First Installment Date</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Last Installment Date</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Profit Rate</key>
                    <value>{slot_1420_Reserved1}</value>
                </entry>
                <entry>
                    <key>Profit Amount</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Purchaser Name</key>
                    <value>{slot_FullName}</value> 
                </entry>
                <entry>
                    <key>Seller Name</key>
                    <value>DUBAI ISLAMIC BANK</value>
                </entry>
                <entry>
                    <key>Sale Date</key>
                    <value>{slot_sale_date}</value>
                </entry>
                <entry>
                    <key>NBC Sukuk Reference Number</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Number of NBC Sukuk</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Doc List</key>
                    <value/>
                </entry>
                <entry>
                    <key>Card Type</key>
                    <value>{slot_productcode}</value>
                </entry>
                <entry>
                    <key>Credit Limit</key>
                    <value>{slot_user_credit_limit}</value>
                </entry>
                <entry>
                    <key>Required Name on Card</key> 
                    <value>{slot_name_on_card}</value>
                </entry>
                <entry>
                    <key>Payment Preference</key>
                    <value>{slot_payment_preferencef}</value>
                </entry>
                <entry>
                    <key>Emirates Skywards Number</key>
                    <value>{slot_skywards_number}</value>
                </entry>
                <entry>
                    <key>Cheque Required</key>
                    <value>{slot_cheque_required}</value>
                </entry>
                <entry>
                    <key>Docs Only</key>
                    <value>N</value>
                </entry>
                <entry>
                    <key>Date Of Joining</key>
                    <value>{slot_DateOfJoining}</value>
                </entry>
                <entry>
                    <key>Salary</key>
                    <value>{slot_MonthlySalary}</value>
                </entry>
                <entry>
                    <key>Residing Since</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Employer Name</key>
                    <value>{slot_employer_name}</value>
                </entry>
                <entry>
                    <key>Additional Income</key>
                    <value/>
                </entry>
                <entry>
                    <key>Existing Finance</key>
                    <value/>
                </entry>
                <entry>
                    <key>Cheque Image1</key>
                    <value/>
                </entry>
                <entry>
                    <key>Cheque Image2</key>
                    <value/>
                </entry>
                <entry>
                    <key>Cheque Image3</key>
                    <value/>
                </entry>
                <entry>
                    <key>Cheque Image4</key>
                    <value/>
                </entry>
                <entry>
                    <key>Net Finance Amount</key>
                    <value></value>
                </entry>
                <entry>
                    <key>DSA Account Number</key>
                    <value>{slot_DSA_Account_Number}</value>
                </entry>
                <entry>
                    <key>QUANTITY</key>
                    <value>{slot_temp_quantity}</value>
                </entry>
                <entry>
                    <key>MONTHLY_QUANTITY</key>
                    <value>{slot_temp_monthly_quantity}</value>
                </entry>
                <entry>
                    <key>PRICE</key>
                    <value>{slot_temp_price}</value>
                </entry>
                <entry>
                    <key>PRICE_IN_WORDS</key>
                    <value>{slot_temp_price_in_words}</value>
                </entry>
                <entry>
                    <key>CustomerName</key>
                    <value>{slot_FullName}</value>
                </entry>
                <entry>
                    <key>Income</key>
                    <value>{slot_MonthlySalary}</value>
                </entry>
                <entry>
                    <key>Profile</key>
                    <value/>
                </entry>
                <entry>
                    <key>Marital Status</key>
                    <value/>
                </entry>
                <entry>
                    <key>Family DIB</key>
                    <value/>
                </entry>
                <entry>
                    <key>Numberdependencies</key>
                    <value/>
                </entry>
                <entry>
                    <key>Child In School</key>
                    <value/>
                </entry>
                <entry>
                    <key>Accommodation</key>
                    <value/>
                </entry>
                <entry>
                    <key>Accommodation Type</key>
                    <value/>
                </entry>
                <entry>
                    <key>Number Of Properties</key>
                    <value/>
                </entry>
                <entry>
                    <key>Demostic workers employed</key>
                    <value/>
                </entry>
                <entry>
                    <key>Total Wages Paid</key>
                    <value/>
                </entry>
                <entry>
                    <key>Monthly Payment</key>
                    <value/>
                </entry>
                <entry>
                    <key>Provide Maintenance</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected Installment Amount bps100</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected Installment Amount bps200</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected Installment Amount bps300</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected Installment Amount bps400</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected DBR bps100</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected DBR bps200</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected DBR  bps300</key>
                    <value/>
                </entry>
                <entry>
                    <key>Expected DBR bps400</key>
                    <value/>
                </entry>
                <entry>
                    <key>Monthly food expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Average Health Expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Travel expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Utility cost</key>
                    <value/>
                </entry>
                <entry>
                    <key>Insurence expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Other expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Housing expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Property taxes</key>
                    <value/>
                </entry>
                <entry>
                    <key>Wages domestic workers</key>
                    <value/>
                </entry>
                <entry>
                    <key>Education expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Extended family maintenance</key>
                    <value/>
                </entry>
                <entry>
                    <key>Costs of maintaining services</key>
                    <value/>
                </entry>
                <entry>
                    <key>Monthly Living Expenses</key>
                    <value/>
                </entry>
                <entry>
                    <key>Disposable Income expenses</key>
                    <value/>
                </entry>
                <entry>
                   <key>AffordabilityFlag</key>
                   <value/>
                </entry>
                <entry>
                    <key>ChannelRefNo</key>
                    <value>{slot_correlation_id}</value>
                </entry>
                <entry>
                    <key>Channel</key>
                    <value>DPA</value>
                </entry>
                <entry>
                    <key>ChannelMobileNo</key>
                    <value>{slot_rmn_contry_code}</value>
                </entry>
                <entry>
                    <key>TemplateType</key>
                    <value>Contract_URL_Notification</value>
                </entry>
                <entry>
                    <key>Branch Name</key>
                    <value>{slot_BranchName}</value>
                </entry>
                <entry>
                    <key>Cheque Amount</key>
                    <value>{slot_user_credit_limit}</value>
                </entry>
                <entry>
                    <key>BookingDay</key>
                    <value>{slot_1420_Reserved2}</value>
                </entry>
            </MessageRequestBody>
        </TransactionAlertRequest>
    """
    #xml=xml_preprocess(contract_service)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_contract_completion_request=str(DigitalSignatureClient3(contract_service,privkey))
    # print("_------------------------>",slot_get_offer_request)
    
    
    
    
