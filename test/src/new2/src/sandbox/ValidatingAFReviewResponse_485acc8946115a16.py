def run():
    global slot_af_review_res
    global slot_abort
    global slot_FeeAmount
    global slot_min_FoodExpenses
    global slot_min_HousingRentExpenses
    global slot_min_AverageEducationExpenses_ser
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
    global slot_avg_AverageEducationExpenses_ser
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
    global slot_af_review_status
    global slot_financeAmount
    global slot_tenor_code
    global slot_tenor_selection
    global slot_Bypass_af_review
    global slot_af_review_res
    global slot_af_review_res
    global slot_af_review_res
    global slot_salary
    global slot_af_review_status
    global slot_FinnOneAPSID
    global slot_af_review_res
    global slot_af_review_res
    global slot_af_review_res
    global slot_eligible_amount
    global slot_financeAmount
    global slot_eligible_amount
    global slot_eligible_amount_temp
    global slot_eligible_amount
    global slot_profit_rate
    global slot_installment_amount
    global slot_profitrate_temp_picsum
    global slot_profit_rate
    global slot_profitrate_temp_picsum_pa
    global slot_af_offer_amount
    global slot_FirstInstallmentAmount_temp
    global slot_af_review_status
    global slot_txn_log_to_producer
    global slot_af_review_status
    global slot_txn_log_to_producer
    global slot_min_FoodExpenses
    global slot_min_HousingRentExpenses
    global slot_min_AverageEducationExpenses_ser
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
    global slot_avg_AverageEducationExpenses_ser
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
    global slot_af_review_res
    global slot_af_review_res
    global slot_af_review_res
    global slot_eligible_amount
    global slot_profit_rate
    global slot_eligible_amount
    global slot_profit_rate
    global slot_tenor_selection
    if slot_Bypass_af_review == "yes":
        slot_af_review_res = {
            "Data": {
                "customerInformation": {
                    "customerId": "1234567",
                    "employments": {
                        "employerCode": "1357",
                        "employerName": "Abu Dhabi Ports",
                        "salaryInformation": {
                            "frequency": "MONTHLY",
                            "salaryDay": "25",
                            "grossSalary": "100000",
                            "monthlySalary": "100000",
                            "salaryCurrency": "AED"
                        }
                    }
                },
                "CustomerRiskReview": {
                    "cratRiskClassificationCode": "AN",
                    "nextReviewDate": "24OCT2024",
                    "crmCaseDetails": {
                        "crmCaseRequiredFlag": "N",
                        "crmCaseCreateFlag": "N"
                    }
                },
                "CustomerAffordability": {
                    "CustomerAffordabilityDetails": [
                        {
                            "ThresholdType": "AVG",
                            "MonthlyFoodExpenses": "112",
                            "AvgHealthcareExpenses": "36",
                            "TravelExpenses": "43",
                            "InsuranceTakafulExpenses": "0",
                            "UtilityInternetMobileCosts": "17",
                            "OthersExpectedExpenses": "105",
                            "MiscellaneousExpenses": "7",
                            "HousingRentExpenses": "120",
                            "PropertyTaxes": None,
                            "WagesPaidDomesticWorkers": "8",
                            "AverageEducationExpenses": "12.8",
                            "ChildSpousalExpenses": None,
                            "CostMaintenanceServices": "0"
                        },
                        {
                            "ThresholdType": "MIN",
                            "MonthlyFoodExpenses": "112",
                            "AvgHealthcareExpenses": "36",
                            "TravelExpenses": "43",
                            "InsuranceTakafulExpenses": "0",
                            "UtilityInternetMobileCosts": "17",
                            "OthersExpectedExpenses": "105",
                            "MiscellaneousExpenses": "7",
                            "HousingRentExpenses": "120",
                            "PropertyTaxes": None,
                            "WagesPaidDomesticWorkers": "8",
                            "AverageEducationExpenses": "12.8",
                            "ChildSpousalExpenses": None,
                            "CostMaintenanceServices": "0"
                        }
                    ]
                },
                "financeInformation": {
                    "financeApplicationId": 10057896,
                    "financeAmount": 90000,
                    "product": "MO66",
                    "profits": {
                        "profitRate": 3
                    },
                    "installment": {
                        "installmentAmount": 2595,
                        "firstInstallmentAmount": 2595,
                        "StartDate": None,
                        "maturityDate": None,
                        "finalEMIAmount": 2550,
                        "profitAmount": 20000
                    }
                }
            },
            "APIStatus": {
                "statusCode": "AUTOPASS",
                "statusMessage": "SUCCESS",
                "statusDescription": "Success",
                "appStatusDetails": [
                    {
                        "appStatusCode": "000",
                        "appStatusMessage": "Success",
                        "appStatusDescription": "Success"
                    }
                ]
            }
        }
    slot_af_review_res = replace_nulls(slot_af_review_res)
    statusCode = get_element_from_dict(slot_af_review_res, "statusCode")
    slot_abort = "yes"
    slot_FeeAmount = ""
    slot_min_FoodExpenses = ""
    slot_min_HousingRentExpenses = ""
    slot_min_AverageEducationExpenses_ser = ""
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
    slot_avg_AverageEducationExpenses_ser = ""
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
    slot_logo = MINIO_URL_INTERNAL + "/files/picsum_assets/aecb_rejection_new.png"
    slot_LoanDetailsContractSummary={}
    slot_CRMCaseCreated = ""
    slot_CRATRating = ""
    slot_af_review_status = ""
    slot_financeAmount = ""
    slot_tenor_code = slot_tenor_selection
    if statusCode in ["AUTOPASS", "REFERRAL"]:
        slot_salary = get_element_from_dict(slot_af_review_res, "monthlySalary")
        slot_af_review_status = "referral" if statusCode == "REFERRAL" else "autopass"
        CustomerAffordabilityDetails = get_element_from_dict(slot_af_review_res, "CustomerAffordabilityDetails")
        for details in CustomerAffordabilityDetails:
            if details["ThresholdType"] == "MIN":
                slot_min_FoodExpenses = details.get("MonthlyFoodExpenses", "0")
                slot_min_HousingRentExpenses = details.get("HousingRentExpenses","0")
                slot_min_AverageEducationExpenses_ser = details.get("AverageEducationExpenses","0")
                slot_min_AvgHealthcareExpenses = details.get("AvgHealthcareExpenses","0")
                slot_min_InsuranceTakafulExpenses = details.get("InsuranceTakafulExpenses","0")
                slot_min_TravelExpenses = details.get("TravelExpenses","0")
                slot_min_PropertyTaxes = "0" if details.get("PropertyTaxes") is None else details.get("PropertyTaxes")
                slot_min_UtilityInternetMobileCosts = details.get("UtilityInternetMobileCosts","0")
                slot_min_ChildSpousalExpenses = "0" if details.get("ChildSpousalExpenses") is None else details.get("ChildSpousalExpenses")
                slot_min_WagesPaidDomesticWorkers = details.get("WagesPaidDomesticWorkers","0")
                slot_min_CostMaintenanceServices = details.get("CostMaintenanceServices","0")
                slot_min_OthersExpectedExpenses = details.get("OthersExpectedExpenses","0")
                slot_min_MiscellaneousExpenses = details.get("MiscellaneousExpenses","0")
            else:
                slot_avg_FoodExpenses = details.get("MonthlyFoodExpenses","0")
                slot_avg_HousingRentExpenses = details.get("HousingRentExpenses","0")
                slot_avg_AverageEducationExpenses_ser = details.get("AverageEducationExpenses","0")
                slot_avg_AvgHealthcareExpenses = details.get("AvgHealthcareExpenses","0")
                slot_avg_InsuranceTakafulExpenses = details.get("InsuranceTakafulExpenses","0")
                slot_avg_TravelExpenses = details.get("TravelExpenses","0")
                slot_avg_PropertyTaxes = "0" if details.get("PropertyTaxes") is None else details.get("PropertyTaxes")
                slot_avg_UtilityInternetMobileCosts = details.get("UtilityInternetMobileCosts","0")
                slot_avg_ChildSpousalExpenses = "0" if details.get("ChildSpousalExpenses") is None else details.get("ChildSpousalExpenses")
                slot_avg_WagesPaidDomesticWorkers = details.get("WagesPaidDomesticWorkers","0")
                slot_avg_CostMaintenanceServices = details.get("CostMaintenanceServices","0")
                slot_avg_OthersExpectedExpenses = details.get("OthersExpectedExpenses","0")
                slot_avg_MiscellaneousExpenses = details.get("MiscellaneousExpenses","0")
        slot_FinnOneAPSID = get_element_from_dict(slot_af_review_res, "financeApplicationId")
        if statusCode in ["AUTOPASS", "REFERRAL"]:
            slot_eligible_amount = get_element_from_dict(slot_af_review_res, "financeAmount")
            slot_financeAmount = slot_eligible_amount
            slot_eligible_amount_temp = slot_eligible_amount
            slot_profit_rate = get_element_from_dict(slot_af_review_res, "profitRate")
            slot_installment_amount = get_element_from_dict(slot_af_review_res, "installmentAmount")
            
            slot_profitrate_temp_picsum = slot_profit_rate
            slot_profitrate_temp_picsum_pa = str(slot_profit_rate) + "% pa"
            slot_af_offer_amount = customize_amount(slot_eligible_amount)
            slot_FirstInstallmentAmount_temp = customize_amount(calculate_emi(float(slot_eligible_amount), float(slot_profit_rate), int(slot_tenor_selection)))
    elif statusCode == "LOS80":
        slot_af_review_status = "autoreject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Auto Reject")
    
    else:
        slot_af_review_status = "abort"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Review Invalid statusCode - {statusCode} ")
