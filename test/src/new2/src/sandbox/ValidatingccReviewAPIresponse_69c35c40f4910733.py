def run():
    global slot_bypass_review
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
    global slot_limit_modified
    global slot_DSA_Account_Number
    global slot_OutStandingLimit_modified
    global slot_OutStandingLimit_before_modification
    global slot_1420_Reserved1
    global slot_1420_Reserved2
    global slot_review_service_res
    global slot_CRATRating
    global slot_CRMCaseCreated
    global slot_review_service_res
    global slot_abort
    global slot_LoanDetailsContractSummary
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_BranchName
    global slot_AssetValue
    global slot_FeeAmount
    global slot_FinanceAccountInformation
    global slot_1420_Reserved1
    global slot_1420_Reserved2
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_1420_abort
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
    global slot_review_counter_offer_details
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_1420_Reserved4
    global slot_DSA_Account_Number
    global slot_1420_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1420_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1420_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_review_service_res
    global slot_OutStandingLimit
    global slot_OutStandingLimit_modified
    global slot_OutStandingLimit_before_modification
    global slot_CRATRating
    global slot_CRMCaseCreated
    global slot_review_counter_offer_details
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_CRATRating
    global slot_CRMCaseCreated
    global slot_statuscode
    global slot_review_counter_offer_details
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_review_counter_offer_details
    if slot_bypass_review:
        slot_review_service_res = """
        <soapenv:Envelope
    	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    	<env:Header
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<wsa:Action>http://xmlns.soa.dib.ae/wsdl/CompositeService2/PFPostTransfer</wsa:Action>
    		<wsa:MessageID>urn:77cd9cbc-2bb6-11ee-b28c-0021f68ea719</wsa:MessageID>
    		<wsa:ReplyTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    			<wsa:ReferenceParameters>
    				<instra:tracking.ecid
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0060MEVw17JDg^T_I9h8if007Rca0000h1
    				</instra:tracking.ecid>
    				<instra:tracking.FlowEventId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">482592020
    				</instra:tracking.FlowEventId>
    				<instra:tracking.FlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">22626958
    				</instra:tracking.FlowId>
    				<instra:tracking.CorrelationFlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OaILXW2Dg^T_I9w0yf1^^IiA001651
    				</instra:tracking.CorrelationFlowId>
    				<instra:tracking.quiescing.SCAEntityId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">12431
    				</instra:tracking.quiescing.SCAEntityId>
    			</wsa:ReferenceParameters>
    		</wsa:ReplyTo>
    		<wsa:FaultTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    		</wsa:FaultTo>
    	</env:Header>
    	<env:Body
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<PFPostTransferResponse
    			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    			xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    			xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    			xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
    			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer">
    			<inp1:MessageResponseHeader>
    				<ns1:ServiceId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1420
    				</ns1:ServiceId>
    				<ns1:ServiceRequestorId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    				</ns1:ServiceRequestorId>
    				<ns1:ServiceProviderId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
    				</ns1:ServiceProviderId>
    				<ns1:RequestID
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1690377256742
    				</ns1:RequestID>
    				<Language
    					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    				</Language>
    				<ns1:TimeStamp
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230726
    				</ns1:TimeStamp>
    				<ns1:RequestLifeCycleStage
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    				</ns1:RequestLifeCycleStage>
    				<ns1:MessageStatus
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    				</ns1:MessageStatus>
    			</inp1:MessageResponseHeader>
    			<inp1:MessageResponseBody>
    				<inp1:CRATRating>AN</inp1:CRATRating>
    				<inp1:CRMCaseCreated>N</inp1:CRMCaseCreated>
    				<inp1:StatusCode>GTWPFCRD000</inp1:StatusCode>
    				<inp1:StatusDescription>Successful</inp1:StatusDescription>
    				<inp1:IsCustomerConsent/>
    				<inp1:OTPRequired>Y</inp1:OTPRequired>
    				<inp1:SecurityQuestionRequired>N</inp1:SecurityQuestionRequired>
    				<inp1:AECBValidationStatus>S</inp1:AECBValidationStatus>
    				<inp1:AECBScore/>
    				<inp1:CustomerAffordabilityDetails>
    					<inp1:CustomerExpensesMinThreshold>
    						<inp1:MonthlyFoodExpenses>81</inp1:MonthlyFoodExpenses>
    						<inp1:AvgHealthcareExpenses>11</inp1:AvgHealthcareExpenses>
    						<inp1:TravelExpenses>22</inp1:TravelExpenses>
    						<inp1:InsuranceTakafulExpenses>0</inp1:InsuranceTakafulExpenses>
    						<inp1:UtilityInternetMobileCosts>6</inp1:UtilityInternetMobileCosts>
    						<inp1:OthersExpectedExpenses>48</inp1:OthersExpectedExpenses>
    						<inp1:MiscellaneousExpenses>3</inp1:MiscellaneousExpenses>
    						<inp1:HousingRentExpenses>55</inp1:HousingRentExpenses>
    						<inp1:PropertyTaxes/>
    						<inp1:WagesPaidDomesticWorkers>0</inp1:WagesPaidDomesticWorkers>
    						<inp1:AverageEducationExpenses>0</inp1:AverageEducationExpenses>
    						<inp1:ChildSpousalExpenses/>
    						<inp1:CostMaintenanceServices>0</inp1:CostMaintenanceServices>
    					</inp1:CustomerExpensesMinThreshold>
    					<inp1:CustomerExpensesAvgThreshold>
    						<inp1:MonthlyFoodExpenses>302</inp1:MonthlyFoodExpenses>
    						<inp1:AvgHealthcareExpenses>111</inp1:AvgHealthcareExpenses>
    						<inp1:TravelExpenses>236</inp1:TravelExpenses>
    						<inp1:InsuranceTakafulExpenses>49</inp1:InsuranceTakafulExpenses>
    						<inp1:UtilityInternetMobileCosts>185</inp1:UtilityInternetMobileCosts>
    						<inp1:OthersExpectedExpenses>550</inp1:OthersExpectedExpenses>
    						<inp1:MiscellaneousExpenses>91</inp1:MiscellaneousExpenses>
    						<inp1:HousingRentExpenses>550</inp1:HousingRentExpenses>
    						<inp1:PropertyTaxes/>
    						<inp1:WagesPaidDomesticWorkers>0</inp1:WagesPaidDomesticWorkers>
    						<inp1:AverageEducationExpenses>0</inp1:AverageEducationExpenses>
    						<inp1:ChildSpousalExpenses/>
    						<inp1:CostMaintenanceServices>0</inp1:CostMaintenanceServices>
    					</inp1:CustomerExpensesAvgThreshold>
    				</inp1:CustomerAffordabilityDetails>
    				<inp1:PostTransferResDetails>
    					<inp1:OldApplicationID>10000424</inp1:OldApplicationID>
    					<inp1:BankReferenceNumber>10000466</inp1:BankReferenceNumber>
    					<inp1:FeeAmount>11700</inp1:FeeAmount>
    					<ns2:Reply_PSCalc
    						xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation">
    						<ns5:FinanceAccountInformation
    							xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
    							<ns5:LoanDetailsContractSummary>
    								<ns5:AssetValue>25714.5</ns5:AssetValue>
    								<ns5:CPTY>0.74</ns5:CPTY>
    								<ns5:Amount>19,120.00</ns5:Amount>
    								<ns5:Currency>Nineteen Thousand One Hundred Twenty</ns5:Currency>
    								<ns5:Tenor>120</ns5:Tenor>
    								<ns5:TransactionDescription>0.0049</ns5:TransactionDescription>
    							</ns5:LoanDetailsContractSummary>
    						</ns5:FinanceAccountInformation>
    					</ns2:Reply_PSCalc>
    					<inp1:EmployerID>19</inp1:EmployerID>
    					<inp1:EmployerDesc>Abu Dhabi Ports</inp1:EmployerDesc>
    					<inp1:LOSUserID>DPAUSER</inp1:LOSUserID>
    					<inp1:BranchName>Main Branch</inp1:BranchName>
    				</inp1:PostTransferResDetails>
    				<inp1:OfferDetails>
    					<inp1:Card>
    						<inp1:PreApproved>
    							<inp1:ProductCode>EKP</inp1:ProductCode>
    							<inp1:ProductTitle/>
    							<inp1:ProductDescription/>
    							<inp1:CreditLimit>40500</inp1:CreditLimit>
    							<inp1:CashLimit/>
    							<inp1:OutStandingLimit>40700</inp1:OutStandingLimit>
    							<inp1:AccountNo/>
    							<inp1:EmployerCode/>
    							<inp1:EmployerName/>
    						</inp1:PreApproved>
    					</inp1:Card>
    					<inp1:UtilizedAmount/>
    					<inp1:AmountInPipeline/>
    				</inp1:OfferDetails>
    			</inp1:MessageResponseBody>
    		</PFPostTransferResponse>
    	</env:Body>
    </soapenv:Envelope>
        """
    
    import json
    import base64
    import math
    
    response_review_ser= replace_nulls(xml_to_dict(slot_review_service_res))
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
    slot_limit_modified = False
    slot_DSA_Account_Number = ""
    slot_OutStandingLimit_modified = "no"
    slot_OutStandingLimit_before_modification = 0
    slot_1420_Reserved1 = ""
    slot_1420_Reserved2 = ""
    
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "GTWPFCRD000":
        slot_CRATRating = str(get_value_of(response_review_ser,"CRATRating")).lower()
        slot_CRMCaseCreated = get_value_of(response_review_ser,"CRMCaseCreated")
        
        # Crat value in ["AN"]
        if slot_CRATRating.lower() in ["an","dn", "ir"] and slot_CRMCaseCreated.lower() in ["n", "no"]:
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
            
            slot_LoanDetailsContractSummary = get_value_of(response_review_ser,"LoanDetailsContractSummary")
            slot_FinnOneAPSID = get_value_of(response_review_ser,"PostTransferResDetails").get("BankReferenceNumber")
            slot_OldApplicationID = get_value_of(response_review_ser,"PostTransferResDetails").get("OldApplicationID")
            slot_BranchName = get_value_of(response_review_ser,"PostTransferResDetails").get("BranchName")
            slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue")
            slot_FeeAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FeeAmount")
            slot_FinanceAccountInformation = get_value_of(response_review_ser,"FinanceAccountInformation")
            slot_1420_Reserved1 = get_value_of(response_review_ser,"PostTransferResDetails").get("CardProfitRate")
            slot_1420_Reserved2 = get_value_of(response_review_ser,"PostTransferResDetails").get("CardBillingDay")
            
            # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
            slot_review_counter_offer_details = get_value_of(response_review_ser, "OfferDetails") if type(get_value_of(response_review_ser, "OfferDetails")) == list else [get_value_of(response_review_ser, "OfferDetails")]
            slot_review_counter_offer_details = get_element_from_dict(remove_namespace(slot_review_service_res), "OfferDetails")
            
            if slot_review_counter_offer_details and slot_review_counter_offer_details.get("Card") and slot_review_counter_offer_details.get("Card").get("PreApproved") :
                slot_OutStandingLimit = slot_review_counter_offer_details.get("Card").get("PreApproved").get("CreditLimit")
                slot_OutStandingLimit = str(slot_OutStandingLimit).replace(" ","").replace(",","")
                slot_OutStandingLimit = float(slot_OutStandingLimit)
                
                if not slot_OutStandingLimit % 500 == 0:
                    slot_OutStandingLimit_modified = "yes"
                    slot_OutStandingLimit_before_modification = str(int(slot_OutStandingLimit))
                slot_OutStandingLimit = str(int(slot_OutStandingLimit - slot_OutStandingLimit % 500))
            
            else:
                pass
            
            if slot_1420_Reserved4 =="Y":
                slot_DSA_Account_Number = get_value_of(response_review_ser,"PostTransferResDetails").get("Reserved3")
             
            
            
            
            
        # CRATRating is IR
        elif slot_CRATRating.lower() in ["an", "ir"] and slot_CRMCaseCreated.lower() in ["y", "yes"]:
           slot_1420_abort = slot_abort = "crm_case_created"
           slot_msg = "Unfortunately we are not able to process our request at this point of time"
           slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","CRMCaseCreated Yes")
           
           
        
        # CRATRating is "UR"
        else:
            slot_1420_abort = slot_abort = "dcrat_ur"
            slot_msg = "Unfortunately we are not able to process your request at this point of time"
            slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","CRATRating UR")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_1420_abort = slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_1420_abort = slot_abort = "los80"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Review Auto Reject")    
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"CC Review API Invalid Response StatusCode - {slot_statuscode}")
