def run():
    global slot_bypass_1443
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
    global slot_txn_ref_num
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_BulkPurchaseReceiptNumber
    global slot_BulkPurchaseRemainingBalance
    global slot_BulkPurchaseExpiryDate
    global slot_BranchName
    global slot_AssetValue
    global slot_TotalPro
    global slot_FeeAmount
    global slot_FirstInstallmentAmount
    global slot_RepeatInstallmentAmount
    global slot_MaturityDate
    global slot_MaturityDate
    global slot_payment_amount_choice_temp
    global slot_FinanceAccountInformation
    global slot_logo
    global slot_LoanDetailsContractSummary
    global slot_CRMCaseCreated
    global slot_CRATRating
    global slot_1443_response
    global slot_1443_response
    global slot_Reserved1
    global slot_Reserved1
    global slot_CRATRating
    global slot_abort
    global slot_1443_response
    global slot_Reserved1
    global slot_Reserved1
    global slot_Reserved1
    global slot_1443_abort
    global slot_abort
    global slot_msg
    global slot_CRATRating
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_txn_ref_num
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_BulkPurchaseReceiptNumber
    global slot_BulkPurchaseRemainingBalance
    global slot_BulkPurchaseExpiryDate
    global slot_BranchName
    global slot_AssetValue
    global slot_TotalPro
    global slot_FeeAmount
    global slot_profitrate
    global slot_FirstInstallmentAmount
    global slot_RepeatInstallmentAmount
    global slot_MaturityDate
    global slot_MaturityDate
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_1443_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_Reserved1
    global slot_1443_abort
    global slot_abort
    global slot_CRATRating
    global slot_Reserved1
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
    global slot_MaturityDate
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global channel_id
    global slot_1443_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_1443_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1443_abort
    global slot_abort
    global slot_CRATRating
    global slot_review_counter_offer_details
    global channel_id
    global channel_id
    global slot_payment_amount_choice
    if slot_bypass_1443:
        slot_1443_response = """
        <PFPostTransferResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageResponseHeader>
          <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1434</ns1:ServiceId>
          <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns1:ServiceRequestorId>
          <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
          <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000000569284</ns1:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230111</ns1:TimeStamp>
          <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
          <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <CRATRating/>
          <CRMCaseCreated/>
          <StatusCode>200</StatusCode>
          <StatusDescription>Success</StatusDescription>
          <IsCustomerConsent/>
          <OTPRequired>Y</OTPRequired>
          <SecurityQuestionRequired>N</SecurityQuestionRequired>
          <AECBValidationStatus>S</AECBValidationStatus>
          <AECBScore>661</AECBScore>
          <CustomerAffordabilityDetails>
             <CustomerExpensesMinThreshold>
                <MonthlyFoodExpenses>81</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>11</AvgHealthcareExpenses>
                <TravelExpenses>22</TravelExpenses>
                <InsuranceTakafulExpenses>0</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>6</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>48</OthersExpectedExpenses>
                <MiscellaneousExpenses>3</MiscellaneousExpenses>
                <HousingRentExpenses>60</HousingRentExpenses>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers>0</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>0</AverageEducationExpenses>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices>0</CostMaintenanceServices>
             </CustomerExpensesMinThreshold>
             <CustomerExpensesAvgThreshold>
                <MonthlyFoodExpenses>302</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>111</AvgHealthcareExpenses>
                <TravelExpenses>236</TravelExpenses>
                <InsuranceTakafulExpenses>49</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>185</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>550</OthersExpectedExpenses>
                <MiscellaneousExpenses>91</MiscellaneousExpenses>
                <HousingRentExpenses>600</HousingRentExpenses>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers>0</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>0</AverageEducationExpenses>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices>0</CostMaintenanceServices>
             </CustomerExpensesAvgThreshold>
          </CustomerAffordabilityDetails>
          <PostTransferResDetails xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/sp/ValidateCustomerAtFinnOne" xmlns:ns4="http://xmlns.oracle.com/pcbpel/adapter/db/NationalBondsApplication/PFPostTransferServiceComposite/ValidateCustomerAtFinnOne">
             <OldApplicationID>1202893</OldApplicationID>
             <BankReferenceNumber>7736018</BankReferenceNumber>
             <FeeAmount>520</FeeAmount>
             <EmployerID>1085</EmployerID>
             <EmployerDesc>Paris Gallery LLC</EmployerDesc>
             <LOSUserID>MBUSER</LOSUserID>
             <Reserved1>REFERAL</Reserved1>
             <Reserved2>83420</Reserved2>
             <BranchName>Main Branch</BranchName>
          </PostTransferResDetails>
       </MessageResponseBody>
    </PFPostTransferResponse>
    """
    
    
    import json
    import base64
    import math
    from datetime import datetime
    print("slot_1443_response",slot_1443_response)
    response_review_ser = replace_nulls(xml_to_dict(slot_1443_response))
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
    slot_txn_ref_num = ""
    slot_SukukStartSerialNumber = ""
    slot_SukukEndSerialNumber = ""
    slot_SukukNumber = ""
    slot_BulkPurchaseReceiptNumber = ""
    slot_BulkPurchaseRemainingBalance = ""
    slot_BulkPurchaseExpiryDate = ""
    
    slot_BranchName = ""
    slot_AssetValue = ""
    slot_TotalPro = ""
    slot_FeeAmount = ""
    
    slot_FirstInstallmentAmount = ""
    slot_RepeatInstallmentAmount = ""
    slot_MaturityDate = ""
    slot_MaturityDate = ""
    
    slot_payment_amount_choice_temp = ""
    slot_FinanceAccountInformation = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    slot_LoanDetailsContractSummary={}
    slot_CRMCaseCreated = ""
    slot_CRATRating = ""
    
    print("MessageResponseBody",get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
    print("response_review_ser",response_review_ser)
    
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "200":
        
        
        slot_Reserved1 = get_value_of(response_review_ser,"Reserved1")
        slot_Reserved1 = slot_Reserved1 if slot_Reserved1 else ""
        
        
        if slot_Reserved1 in ["AUTOREJECT","HARDREJECT"]:
            slot_1443_abort = slot_abort="ur"
            slot_msg = "Unfortunately we are not able to process your request at this point of time"
            slot_CRATRating = "ur"
            
            
        else:
            # CRAT IR Case
            if slot_Reserved1 in ["REFERAL","CPVQ","UNDQ","REFERRAL"]:
                slot_1443_abort = slot_abort = "ir"
                slot_CRATRating = "ir"
                
            # AN Case
            elif slot_Reserved1:
                slot_1443_abort = slot_abort = "no"
                slot_CRATRating = "an"
        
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
            
            slot_FinnOneAPSID = get_value_of(response_review_ser,"PostTransferResDetails").get("BankReferenceNumber","")
            slot_OldApplicationID = get_value_of(response_review_ser,"PostTransferResDetails").get("OldApplicationID","")
            slot_txn_ref_num = get_value_of(response_review_ser,"PostTransferResDetails").get("NBCTransactionReferenceNumber","")
            slot_SukukStartSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukStartSerialNumber","")
            slot_SukukEndSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukEndSerialNumber","")
            slot_SukukNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukNumber","")
            slot_BulkPurchaseReceiptNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseReceiptNumber","")
            slot_BulkPurchaseRemainingBalance = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseRemainingBalance","")
            slot_BulkPurchaseExpiryDate = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseExpiryDate","")
            # slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount")
            slot_BranchName = get_value_of(response_review_ser,"PostTransferResDetails").get("BranchName","")
            slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue","0")
            slot_TotalPro = get_value_of(response_review_ser,"PostTransferResDetails").get("TotalPro","")
            slot_FeeAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FeeAmount","0")
            # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
            slot_profitrate = get_value_of(response_review_ser,"PostTransferResDetails").get("PFProfitRate")
            slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount","0")
            slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount","0")
            slot_MaturityDate = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate","")
            slot_MaturityDate = datetime.strptime(get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate"), '%d-%b-%Y').strftime('%d/%m/%Y') if slot_MaturityDate else ""
            slot_review_counter_offer_details = get_element_from_dict(response_review_ser, "OfferDetails")
            if slot_review_counter_offer_details:
                slot_payment_amount_choice_temp = get_element_from_dict(slot_review_counter_offer_details, "OutstandingLimit")
            else:
                slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
        
        
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_1443_abort = slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
    
    # UR Case
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_1443_abort = slot_abort = "los80"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Auto Reject")    
        
    else:
        slot_1443_abort = slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF STL Review API Invalid Response")
    
    
    print("slot_CRATRating ==>",slot_CRATRating)
    print("slot_abort==>",slot_abort)
    
    
