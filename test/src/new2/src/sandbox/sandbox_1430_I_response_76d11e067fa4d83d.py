def run():
    global slot_bypass_1430
    global slot_abort
    global slot_FeeAmount
    global slot_min_FoodExpenses
    global slot_min_HousingRentExpenses
    global slot_min_AverageEducationExpenses
    global slot_min_AvgHealthcareExpenses
    global slot_min_InsuranceTakafulExpenses
    global slot_min_TravelExpenses
    global slot_min_PropertyTaxes
    global slot_min_UtilityInternetMobileCosts
    global slot_min_ChildSpousalExpenses
    global slot_min_WagesPaidDomesticWorkers
    global slot_min_CostMaintenanceServices
    global slot_min_OthersExpectedExpenses
    global slot_min_MiscellaneousExpenses
    global slot_avg_FoodExpenses
    global slot_avg_HousingRentExpenses
    global slot_avg_AverageEducationExpenses
    global slot_avg_AvgHealthcareExpenses
    global slot_avg_InsuranceTakafulExpenses
    global slot_avg_TravelExpenses
    global slot_avg_PropertyTaxes
    global slot_avg_UtilityInternetMobileCosts
    global slot_avg_ChildSpousalExpenses
    global slot_avg_WagesPaidDomesticWorkers
    global slot_avg_CostMaintenanceServices
    global slot_avg_OthersExpectedExpenses
    global slot_avg_MiscellaneousExpenses
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_BranchName
    global slot_AssetValue
    global slot_FeeAmount
    global slot_payment_amount_choice_temp
    global slot_FinanceAccountInformation
    global slot_logo
    global slot_LoanDetailsContractSummary
    global slot_OutStandingLimit_modified
    global slot_CRMCaseCreated
    global slot_CRATRating
    global slot_limit_modified
    global slot_1430_Reserved1
    global slot_1430_Reserved2
    global slot_ccstl_dsa_number
    global slot_CardProfitRate
    global slot_CardBillingDay
    global slot_response_1430
    global slot_response_1430
    global slot_CRATRating
    global slot_CRMCaseCreated
    global slot_PostTransferResDetails
    global slot_1430_Reserved1
    global slot_1430_Reserved1v
    global slot_1430_Reserved5
    global slot_DSA_Account_Number
    global slot_response_1430
    global slot_CRATRating
    global slot_1430_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1430_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_1430_Reserved1
    global slot_abort
    global slot_LoanDetailsContractSummary
    global slot_PostTransferResDetails
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_BranchName
    global slot_AssetValue
    global slot_1430_Reserved1
    global slot_1430_Reserved2
    global slot_ccstl_dsa_number
    global slot_CardBillingDay
    global slot_CardProfitRate
    global slot_FeeAmount
    global slot_FeeAmount
    global slot_OutStandingLimit
    global slot_FeeAmount
    global slot_FinanceAccountInformation
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1430_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_1430_Reserved1
    global slot_min_FoodExpenses
    global slot_min_HousingRentExpenses
    global slot_min_AverageEducationExpenses
    global slot_min_AvgHealthcareExpenses
    global slot_min_InsuranceTakafulExpenses
    global slot_min_TravelExpenses
    global slot_min_PropertyTaxes
    global slot_min_UtilityInternetMobileCosts
    global slot_min_ChildSpousalExpenses
    global slot_min_WagesPaidDomesticWorkers
    global slot_min_CostMaintenanceServices
    global slot_min_OthersExpectedExpenses
    global slot_min_MiscellaneousExpenses
    global slot_avg_FoodExpenses
    global slot_avg_HousingRentExpenses
    global slot_avg_AverageEducationExpenses
    global slot_avg_AvgHealthcareExpenses
    global slot_avg_InsuranceTakafulExpenses
    global slot_avg_TravelExpenses
    global slot_avg_PropertyTaxes
    global slot_avg_UtilityInternetMobileCosts
    global slot_avg_ChildSpousalExpenses
    global slot_avg_WagesPaidDomesticWorkers
    global slot_avg_CostMaintenanceServices
    global slot_avg_OthersExpectedExpenses
    global slot_avg_MiscellaneousExpenses
    global slot_FeeAmount
    global slot_OutStandingLimit_modified
    global slot_OutStandingLimit_before_modification
    global slot_FeeAmount
    global slot_OutStandingLimit
    global slot_1430_Reserved4
    global slot_DSA_Account_Number
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_PostTransferResDetails
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_statuscode
    global slot_OutStandingLimit
    global slot_FeeAmount
    global slot_OutStandingLimit
    if slot_bypass_1430:
        slot_response_1430 = """<PFPostTransferResponse xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer">
       <MessageResponseHeader>
          <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1430</ns1:ServiceId>
          <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns1:ServiceRequestorId>
          <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
          <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA1100100055333</ns1:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
          <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230602</ns1:TimeStamp>
          <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
          <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <CRATRating>AN</CRATRating>
          <CRMCaseCreated>Y</CRMCaseCreated>
          <StatusCode>GTWPFCRD000</StatusCode>
          <StatusDescription>Successful</StatusDescription>
          <IsCustomerConsent/>
          <OTPRequired>Y</OTPRequired>
          <SecurityQuestionRequired>N</SecurityQuestionRequired>
          <AECBValidationStatus>S</AECBValidationStatus>
          <AECBScore/>
          <CustomerAffordabilityDetails>
             <CustomerExpensesMinThreshold>
                <MonthlyFoodExpenses>134</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>85</AvgHealthcareExpenses>
                <TravelExpenses>53</TravelExpenses>
                <InsuranceTakafulExpenses>1</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>5</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>128</OthersExpectedExpenses>
                <MiscellaneousExpenses>12</MiscellaneousExpenses>
                <HousingRentExpenses>500</HousingRentExpenses>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers>50</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>40</AverageEducationExpenses>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices>0</CostMaintenanceServices>
             </CustomerExpensesMinThreshold>
             <CustomerExpensesAvgThreshold>
                <MonthlyFoodExpenses>919</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>382</AvgHealthcareExpenses>
                <TravelExpenses>751</TravelExpenses>
                <InsuranceTakafulExpenses>386</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>586</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>1750</OthersExpectedExpenses>
                <MiscellaneousExpenses>282</MiscellaneousExpenses>
                <HousingRentExpenses>5000</HousingRentExpenses>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers>500</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>400</AverageEducationExpenses>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices>0</CostMaintenanceServices>
             </CustomerExpensesAvgThreshold>
          </CustomerAffordabilityDetails>
          <ProductConfigs xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
             <ConfigDetail>
                <producttype>CARDSTLNTML</producttype>
                <productcategory>CREDIT</productcategory>
                <code>COVR_CRD</code>
                <description>PRIME CARD</description>
                <productcode>SCC</productcode>
                <productdesc>CLASSIC - STL NON-TML</productdesc>
                <segment_type>534</segment_type>
                <scheme_type>1096</scheme_type>
                <lowerlimit>3000</lowerlimit>
                <upperlimit>100000</upperlimit>
                <rfield1>SC</rfield1>
                <rfield2>LP</rfield2>
                <rfield3>4000</rfield3>
                <rfield4>B</rfield4>
                <rfield5/>
             </ConfigDetail>
             <ConfigDetail>
                <producttype>CARDSTLNTML</producttype>
                <productcategory>CREDIT</productcategory>
                <code>COVR_CRD</code>
                <description>PRIME CARD</description>
                <productcode>SCG</productcode>
                <productdesc>GOLD - STL NON-TML</productdesc>
                <segment_type>534</segment_type>
                <scheme_type>1097</scheme_type>
                <lowerlimit>3000</lowerlimit>
                <upperlimit>125000</upperlimit>
                <rfield1>SC</rfield1>
                <rfield2>LP</rfield2>
                <rfield3>4000</rfield3>
                <rfield4>B</rfield4>
                <rfield5/>
             </ConfigDetail>
             <ConfigDetail>
                <producttype>CARDSTLNTML</producttype>
                <productcategory>CREDIT</productcategory>
                <code>COVR_CRD</code>
                <description>PRIME CARD</description>
                <productcode>SCP</productcode>
                <productdesc>PLATINUM - STL NON-TML</productdesc>
                <segment_type>534</segment_type>
                <scheme_type>1099</scheme_type>
                <lowerlimit>3000</lowerlimit>
                <upperlimit>150000</upperlimit>
                <rfield1>SC</rfield1>
                <rfield2>LP</rfield2>
                <rfield3>4000</rfield3>
                <rfield4>B</rfield4>
                <rfield5/>
             </ConfigDetail>
             <ConfigDetail>
                <producttype>CARDSTLNTML</producttype>
                <productcategory>CREDIT</productcategory>
                <code>COVR_CRD</code>
                <description>PRIME CARD</description>
                <productcode>SCS</productcode>
                <productdesc>SIGNATURE - STL NON-TML</productdesc>
                <segment_type>534</segment_type>
                <scheme_type>1100</scheme_type>
                <lowerlimit>10000</lowerlimit>
                <upperlimit>250000</upperlimit>
                <rfield1>SC</rfield1>
                <rfield2>LP</rfield2>
                <rfield3>15000</rfield3>
                <rfield4>B</rfield4>
                <rfield5/>
             </ConfigDetail>
          </ProductConfigs>
          <PostTransferResDetails xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
             <OldApplicationID>7523084</OldApplicationID>
             <BankReferenceNumber>7835422</BankReferenceNumber>
             <FeeAmount>25000</FeeAmount>
             <ns2:Reply_PSCalc xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation">
                <ns5:FinanceAccountInformation xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
                   <ns5:LoanDetailsContractSummary>
                      <ns5:AssetValue>25714.5</ns5:AssetValue>
                      <ns5:CPTY>4.65</ns5:CPTY>
                      <ns5:Amount>119,500.00</ns5:Amount>
                      <ns5:Currency>One Hundred Nineteen Thousand Five Hundred</ns5:Currency>
                      <ns5:Tenor>120</ns5:Tenor>
                      <ns5:TransactionDescription>0.0306</ns5:TransactionDescription>
                   </ns5:LoanDetailsContractSummary>
                </ns5:FinanceAccountInformation>
             </ns2:Reply_PSCalc>
             <Reserved1>AUTOPASS</Reserved1>
             <BranchName>Main Branch</BranchName>
          </PostTransferResDetails>
       </MessageResponseBody>
    </PFPostTransferResponse>"""
    
    
    import json
    import base64
    import math
    print("slot_response_1430",slot_response_1430)
    response_review_ser = replace_nulls(xml_to_dict(slot_response_1430))
    slot_abort = "yes"
    slot_FeeAmount = ""
    slot_min_FoodExpenses = ""
    slot_min_HousingRentExpenses = ""
    slot_min_AverageEducationExpenses = ""
    slot_min_AvgHealthcareExpenses = ""
    slot_min_InsuranceTakafulExpenses = ""
    slot_min_TravelExpenses = ""
    slot_min_PropertyTaxes = ""
    slot_min_UtilityInternetMobileCosts = ""
    slot_min_ChildSpousalExpenses = ""
    slot_min_WagesPaidDomesticWorkers = ""
    slot_min_CostMaintenanceServices = ""
    slot_min_OthersExpectedExpenses = ""
    slot_min_MiscellaneousExpenses = ""
    
    slot_avg_FoodExpenses = ""
    slot_avg_HousingRentExpenses = ""
    slot_avg_AverageEducationExpenses = ""
    slot_avg_AvgHealthcareExpenses = ""
    slot_avg_InsuranceTakafulExpenses = ""
    slot_avg_TravelExpenses = ""
    slot_avg_PropertyTaxes = ""
    slot_avg_UtilityInternetMobileCosts = ""
    slot_avg_ChildSpousalExpenses = ""
    slot_avg_WagesPaidDomesticWorkers = ""
    slot_avg_CostMaintenanceServices = ""
    slot_avg_OthersExpectedExpenses = ""
    slot_avg_MiscellaneousExpenses = ""
    slot_FinnOneAPSID = ""
    slot_OldApplicationID = ""
    slot_BranchName = ""
    slot_AssetValue = ""
    slot_FeeAmount = ""
    slot_payment_amount_choice_temp = ""
    slot_FinanceAccountInformation = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    slot_LoanDetailsContractSummary={}
    slot_OutStandingLimit_modified = "no"
    slot_CRMCaseCreated = ""
    slot_CRATRating = ""
    slot_limit_modified = False
    
    slot_1430_Reserved1 = ""
    slot_1430_Reserved2 = ""
    slot_ccstl_dsa_number = ""
    
    slot_CardProfitRate = ""
    slot_CardBillingDay = ""
    
    print("MessageResponseBody",get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
    print("response_review_ser",response_review_ser)
    
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "GTWPFCRD000":
    
        slot_CRATRating = str(get_value_of(response_review_ser,"CRATRating")).lower()
        slot_CRMCaseCreated = get_value_of(response_review_ser,"CRMCaseCreated")
        
        slot_PostTransferResDetails = get_value_of(response_review_ser,"PostTransferResDetails") if get_value_of(response_review_ser,"PostTransferResDetails") else {}
        slot_1430_Reserved1 = slot_PostTransferResDetails.get("Reserved1","")
        slot_1430_Reserved1v = str(slot_1430_Reserved1).lower()
        slot_1430_Reserved5 = slot_PostTransferResDetails.get("Reserved5","")
        slot_DSA_Account_Number = ""
        
        # CRATRating is not in ["an","ir"]
        if slot_CRATRating == "ur":
            slot_1430_abort = slot_abort = "dcrat_ur"
            slot_msg = "Unfortunately we are not able to process your request at this point of time"
            slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","CRATRating UR")
        
        # Crat value in ["an","ir"]
        else:
             if slot_1430_Reserved1 in ["REFERRAL","AUTOPASS","DN","dn"]:
                slot_abort = "no"
                
                temp1 = get_value_of(response_review_ser, "CustomerExpensesMinThreshold") if type(get_value_of(response_review_ser, "CustomerExpensesMinThreshold")) == list else [get_value_of(response_review_ser, "CustomerExpensesMinThreshold")]
                #print("min threshold ==>",temp1)
                for x in temp1:
                      slot_min_FoodExpenses = x.get("MonthlyFoodExpenses","0")
                      slot_min_HousingRentExpenses = x.get("HousingRentExpenses","0")
                      slot_min_AverageEducationExpenses = x.get("AverageEducationExpenses","0")
                      slot_min_AvgHealthcareExpenses = x.get("AvgHealthcareExpenses","0")
                      slot_min_InsuranceTakafulExpenses = x.get("InsuranceTakafulExpenses","0")
                      slot_min_TravelExpenses = x.get("TravelExpenses","0")
                      slot_min_PropertyTaxes = "0" if x.get("PropertyTaxes") is None else x.get("PropertyTaxes")
                      slot_min_UtilityInternetMobileCosts = x.get("UtilityInternetMobileCosts","0")
                      slot_min_ChildSpousalExpenses = x.get("ChildSpousalExpenses","0")
                      slot_min_WagesPaidDomesticWorkers = x.get("WagesPaidDomesticWorkers","0")
                      slot_min_CostMaintenanceServices = x.get("CostMaintenanceServices","0")
                      slot_min_OthersExpectedExpenses = x.get("OthersExpectedExpenses","0")
                      slot_min_MiscellaneousExpenses = x.get("MiscellaneousExpenses","0")
    
                temp2 = get_value_of(response_review_ser, "CustomerExpensesAvgThreshold") if type(get_value_of(response_review_ser, "CustomerExpensesAvgThreshold")) == list else [get_value_of(response_review_ser, "CustomerExpensesAvgThreshold")]
                for x in temp2:
                      slot_avg_FoodExpenses = x.get("MonthlyFoodExpenses","0")
                      slot_avg_HousingRentExpenses = x.get("HousingRentExpenses","0")
                      slot_avg_AverageEducationExpenses = x.get("AverageEducationExpenses","0")
                      slot_avg_AvgHealthcareExpenses = x.get("AvgHealthcareExpenses","0")
                      slot_avg_InsuranceTakafulExpenses = x.get("InsuranceTakafulExpenses","0")
                      slot_avg_TravelExpenses = x.get("TravelExpenses","0")
                      slot_avg_PropertyTaxes = "0" if x.get("PropertyTaxes") is None else x.get("PropertyTaxes")
                      slot_avg_UtilityInternetMobileCosts = x.get("UtilityInternetMobileCosts","0")
                      slot_avg_ChildSpousalExpenses = x.get("ChildSpousalExpenses","0")
                      slot_avg_WagesPaidDomesticWorkers = x.get("WagesPaidDomesticWorkers","0")
                      slot_avg_CostMaintenanceServices = x.get("CostMaintenanceServices","0")
                      slot_avg_OthersExpectedExpenses = x.get("OthersExpectedExpenses","0")
                      slot_avg_MiscellaneousExpenses = x.get("MiscellaneousExpenses","0")
                
                slot_LoanDetailsContractSummary = get_value_of(response_review_ser,"LoanDetailsContractSummary") if get_value_of(response_review_ser,"LoanDetailsContractSummary") else {}
                slot_PostTransferResDetails = get_value_of(response_review_ser,"PostTransferResDetails") if get_value_of(response_review_ser,"PostTransferResDetails") else {}
                slot_FinnOneAPSID = slot_PostTransferResDetails.get("BankReferenceNumber","")
                slot_OldApplicationID = slot_PostTransferResDetails.get("OldApplicationID","")
                slot_BranchName = slot_PostTransferResDetails.get("BranchName","")
                slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue","0")
                slot_1430_Reserved1 = slot_PostTransferResDetails.get("Reserved1","")
                slot_1430_Reserved2 = slot_PostTransferResDetails.get("Reserved2","")
                slot_ccstl_dsa_number = slot_PostTransferResDetails.get("Reserved3","")
                slot_CardBillingDay = slot_PostTransferResDetails.get("CardBillingDay","")
                slot_CardProfitRate = slot_PostTransferResDetails.get("CardProfitRate","")
                slot_FeeAmount = slot_PostTransferResDetails.get("FeeAmount","0")
                slot_FeeAmount = str(slot_FeeAmount).replace(",","").replace(" ","")
                slot_OutStandingLimit = slot_FeeAmount = float(slot_FeeAmount)
                
                if not slot_OutStandingLimit % 500 == 0:
                      slot_OutStandingLimit_modified = "yes"
                      slot_OutStandingLimit_before_modification = str(int(slot_OutStandingLimit))
                      slot_FeeAmount = slot_OutStandingLimit = str(int(slot_OutStandingLimit - slot_OutStandingLimit % 500))
                
                
                slot_FinanceAccountInformation = get_value_of(response_review_ser,"FinanceAccountInformation") if get_value_of(response_review_ser,"FinanceAccountInformation") else {}
                
                if slot_1430_Reserved4 =="Y":
                      slot_DSA_Account_Number = get_value_of(response_review_ser,"PostTransferResDetails").get("Reserved3")
             
             #UR Case
             else:
                slot_msg = "Unable to process your request. Please try after some time."
                slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Unacceptable Risk")
    
    
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_1430_abort = slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_1430_abort = slot_abort = "los80"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Auto Reject")    
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        
        slot_statuscode = str(get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"CC Review API Invalid Response StatusCode - {slot_statuscode}")
