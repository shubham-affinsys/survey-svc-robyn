def run():
    global slot_bypass_1430
    global slot_abort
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
    global slot_abort
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_BranchName
    global slot_AssetValue
    global slot_FeeAmount
    global slot_payment_amount_choice_temp
    global slot_logo
    global slot_LoanDetailsContractSummary
    global slot_CRMCaseCreated
    global slot_CRATRating
    global slot_response_1430
    global slot_response_1430
    global slot_CRATRating
    global slot_CRMCaseCreated
    global slot_CRATRating
    global slot_abort
    global slot_LoanDetailsContractSummary
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_BranchName
    global slot_AssetValue
    global slot_FeeAmount
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_1430_abort
    global slot_abort
    global slot_msg
    global slot_1430_abort
    global slot_abort
    global slot_txn_log_to_producer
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
    global slot_OutStandingLimit
    global channel_id
    global slot_1430_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_review_service_res
    global slot_review_counter_offer_details
    global channel_id
    global channel_id
    if slot_bypass_1430:
        slot_response_1430 = """<?xml version="1.0" encoding="UTF-8"?>
            <pfp:PFPostTransferRequest
            xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
            xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
            xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
            xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
            xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
            xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
            xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
            xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
            xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
            xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
            xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation"
            xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
            xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
            xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification"
            xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
            xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment"
            xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord"
            xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
            xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
            <pfp:MessageRequestHeader>
                <mes:ServiceId>1430</mes:ServiceId>
                <mes:ServiceRequestorId>MBA</mes:ServiceRequestorId>
                <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
                <mes:RequestID>MBA0000100055791</mes:RequestID>
                <mes:TimeStamp>20230602</mes:TimeStamp>
                <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
                <mes:MessageStatus>Y</mes:MessageStatus>
                <mes:Language>Canonical</mes:Language>
                <mes:DigitalSignature>L39iuCZZ1pHnvlPTZ6l8jmwkLRKaHQ+ldS4+BS33Y/jxlVqU/GhzTwH0eFgll1XTgIJTR1eIPxUr
                    OcuwKIZKzguxVtySO0Sotwiuzsl4mgBqXdPiRbexL2REMn9A2Idtu3Xno3k6UzsAf3h01wrAe0Ht
                    bHdLAW/olLpWcCMK4/w=
                </mes:DigitalSignature>
            </pfp:MessageRequestHeader>
            <pfp:MessageRequestBody>
                <pfp:PostTransferReqDetails>
                    <cus:CustomerRecord>
                        <cus2:CustomerInformation>
                            <cus2:CustomerId>0005834</cus2:CustomerId>
                            <per:PersonInformation>
                                <per:Nationality>AE</per:Nationality>
                                <per:NationalityCode>AE</per:NationalityCode>
                            </per:PersonInformation>
                            <cus2:CustomerType>I</cus2:CustomerType>
                            <cus2:CustomerSegment>JOHARA</cus2:CustomerSegment>
                        </cus2:CustomerInformation>
                    </cus:CustomerRecord>
                    <pfp:ServiceCode>MBSSYSTEM</pfp:ServiceCode>
                    <pfp:ExternalRefernceNumber>MBA0000100055791</pfp:ExternalRefernceNumber>
                    <pfp:CustomerType>I</pfp:CustomerType>
                    <pfp:CustomerNumber>0005834</pfp:CustomerNumber>
                    <pfp:CustomerBranch>001</pfp:CustomerBranch>
                    <pfp:CustomerName>test M name</pfp:CustomerName>
                    <pfp:CustomerAddress>test ad 1 test ad 2 test ad 3 test ad 4</pfp:CustomerAddress>
                    <pfp:CustomerMobile>0537631212</pfp:CustomerMobile>
                    <pfp:CustomerEmail>pravin.jeno-uat@dibuat.ae</pfp:CustomerEmail>
                    <pfp:InternationalBankAccountNumber>AE330240001520000583401</pfp:InternationalBankAccountNumber>
                    <pfp:InternationalBankAccountNumberTitle>test M name</pfp:InternationalBankAccountNumberTitle>
                    <pfp:TransactionAmount>25000</pfp:TransactionAmount>
                    <pfp:TransactionDateTime>06/02/2023 04:20:26 PM</pfp:TransactionDateTime>
                    <pfp:LOSProductID>COVR_CRD</pfp:LOSProductID>
                    <pfp:BankCode>1</pfp:BankCode>
                    <pfp:SegmentType>534</pfp:SegmentType>
                    <pfp:SchemeType>1096</pfp:SchemeType>
                    <pfp:ProductCode>SCC</pfp:ProductCode>
                    <pfp:CurrencyCode>AED</pfp:CurrencyCode>
                    <pfp:TotalAssetValue />
                    <pfp:InsuranceAmount>0</pfp:InsuranceAmount>
                    <pfp:MaintenanceCost>0</pfp:MaintenanceCost>
                    <pfp:ServiceTaxAmount>0</pfp:ServiceTaxAmount>
                    <pfp:ProductCategory>CREDIT</pfp:ProductCategory>
                    <pfp:ChannelCode>MBA</pfp:ChannelCode>
                    <pfp:ChannelBranchCode>878</pfp:ChannelBranchCode>
                    <pfp:ChannelRoleID>CSO</pfp:ChannelRoleID>
                    <pfp:DirectSourcingAgentEmailID>crm2@dib.ae</pfp:DirectSourcingAgentEmailID>
                    <pfp:RequestDate>20230602</pfp:RequestDate>
                    <pfp:TransactionType>CreditCardForSalaryTransferTransaction</pfp:TransactionType>
                    <pfp:ChannelIdentifier>7</pfp:ChannelIdentifier>
                    <pfp:ConsentFlag>1</pfp:ConsentFlag>
                    <pfp:EmployerCode />
                    <pfp:EmployerName>FEDERAL MINISTRY GROUP 2</pfp:EmployerName>
                    <pfp:DateOfJoining>20230601</pfp:DateOfJoining>
                    <pfp:EmbossedName>TEST NAME</pfp:EmbossedName>
                    <pfp:UAEResidentSince>20230601</pfp:UAEResidentSince>
                    <pfp:EKSkywardNumber />
                    <pfp:Reserved1>LP</pfp:Reserved1>
                    <pfp:Reserved2>MBA0000100055790</pfp:Reserved2>
                    <pfp:Reserved3 />
                    <pfp:Reserved4>N</pfp:Reserved4>
                    <pfp:CCSTL>
                        <pfp:isSalChanged>N</pfp:isSalChanged>
                        <pfp:isempChanged>N</pfp:isempChanged>
                        <pfp:additionalRequestField6>FEDERAL MINISTRY GROUP 2</pfp:additionalRequestField6>
                        <pfp:ValidateDecision>APPROVE</pfp:ValidateDecision>
                        <pfp:Salary>
                            <pfp:Amount />
                        </pfp:Salary>
                    </pfp:CCSTL>
                </pfp:PostTransferReqDetails>
            </pfp:MessageRequestBody>
        </pfp:PFPostTransferRequest>"""
    
    import json
    import base64
    import math
    response_review_ser=xml_to_dict(slot_response_1430)
    slot_abort = "yes"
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
    slot_abort = "yes"
    slot_FinnOneAPSID = ""
    slot_OldApplicationID = ""
    slot_BranchName = ""
    slot_AssetValue = ""
    slot_FeeAmount = ""
    slot_payment_amount_choice_temp = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    slot_LoanDetailsContractSummary={}
    slot_CRMCaseCreated = ""
    slot_CRATRating = ""
    
    
    if response_review_ser.get("MessageResponseBody").get("StatusCode") == "GTWPFCRD000":
        slot_CRATRating = get_value_of(response_review_ser,"CRATRating")
        slot_CRMCaseCreated = get_value_of(response_review_ser,"CRMCaseCreated")
        if slot_CRATRating in ["AN","IR"]:
            slot_abort = "no"
            temp1 = get_value_of(response_review_ser, "CustomerExpensesMinThreshold") if type(get_value_of(response_review_ser, "CustomerExpensesMinThreshold")) == list else [get_value_of(response_review_ser, "CustomerExpensesMinThreshold")]
            #print("min threshold ==>",temp1)
            for x in temp1:
                slot_min_FoodExpenses = x.get("MonthlyFoodExpenses")
                slot_min_HousingRentExpenses = x.get("HousingRentExpenses")
                slot_min_AverageEducationExpenses = x.get("AverageEducationExpenses")
                slot_min_AvgHealthcareExpenses = x.get("AvgHealthcareExpenses")
                slot_min_InsuranceTakafulExpenses = x.get("InsuranceTakafulExpenses")
                slot_min_TravelExpenses = x.get("TravelExpenses")
                slot_min_PropertyTaxes = "0" if x.get("PropertyTaxes") is None else x.get("PropertyTaxes")
                slot_min_UtilityInternetMobileCosts = x.get("UtilityInternetMobileCosts")
                slot_min_ChildSpousalExpenses = x.get("ChildSpousalExpenses")
                slot_min_WagesPaidDomesticWorkers = x.get("WagesPaidDomesticWorkers")
                slot_min_CostMaintenanceServices = x.get("CostMaintenanceServices")
                slot_min_OthersExpectedExpenses = x.get("OthersExpectedExpenses")
                slot_min_MiscellaneousExpenses = x.get("MiscellaneousExpenses")
    
            temp2 = get_value_of(response_review_ser, "CustomerExpensesAvgThreshold") if type(get_value_of(response_review_ser, "CustomerExpensesAvgThreshold")) == list else [get_value_of(response_review_ser, "CustomerExpensesAvgThreshold")]
            for x in temp2:
                slot_avg_FoodExpenses = x.get("MonthlyFoodExpenses")
                slot_avg_HousingRentExpenses = x.get("HousingRentExpenses")
                slot_avg_AverageEducationExpenses = x.get("AverageEducationExpenses")
                slot_avg_AvgHealthcareExpenses = x.get("AvgHealthcareExpenses")
                slot_avg_InsuranceTakafulExpenses = x.get("InsuranceTakafulExpenses")
                slot_avg_TravelExpenses = x.get("TravelExpenses")
                slot_avg_PropertyTaxes = "0" if x.get("PropertyTaxes") is None else x.get("PropertyTaxes")
                slot_avg_UtilityInternetMobileCosts = x.get("UtilityInternetMobileCosts")
                slot_avg_ChildSpousalExpenses = x.get("ChildSpousalExpenses")
                slot_avg_WagesPaidDomesticWorkers = x.get("WagesPaidDomesticWorkers")
                slot_avg_CostMaintenanceServices = x.get("CostMaintenanceServices")
                slot_avg_OthersExpectedExpenses = x.get("OthersExpectedExpenses")
                slot_avg_MiscellaneousExpenses = x.get("MiscellaneousExpenses")
            
            slot_LoanDetailsContractSummary = get_value_of(response_review_ser,"LoanDetailsContractSummary")
            slot_FinnOneAPSID = get_value_of(response_review_ser,"PostTransferResDetails").get("BankReferenceNumber")
            slot_OldApplicationID = get_value_of(response_review_ser,"PostTransferResDetails").get("OldApplicationID")
            slot_BranchName = get_value_of(response_review_ser,"PostTransferResDetails").get("BranchName")
            slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue")
            slot_FeeAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FeeAmount")
            # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
            slot_review_counter_offer_details = get_value_of(response_review_ser, "OfferDetails") if type(get_value_of(response_review_ser, "OfferDetails")) == list else [get_value_of(response_review_ser, "OfferDetails")]
            slot_review_counter_offer_details = get_element_from_dict(remove_namespace(slot_review_service_res), "OfferDetails")
            if slot_review_counter_offer_details:
                slot_OutStandingLimit = get_element_from_dict(slot_review_counter_offer_details, "OutstandingLimit")
            else:
                pass
        
        # CRATRating is not in ["AN","IR"]
        else:
            slot_1430_abort = slot_abort = "dcrat_ur"
            slot_msg = "Unfortunately we are not able to process our request at this point of time"
            
    
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_1430_abort = slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_1430_abort = slot_abort = "los80"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Auto Reject")    
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF Review API Invalid Response")
    
    
    
    
    
    
    
    
        
