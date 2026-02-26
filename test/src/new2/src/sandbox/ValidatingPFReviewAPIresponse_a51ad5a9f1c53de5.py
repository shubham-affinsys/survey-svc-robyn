def run():
    global slot_abort
    global slot_abort
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_txn_ref_num
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_BulkPurchaseReceiptNumber
    global slot_BulkPurchaseRemainingBalance
    global slot_BulkPurchaseExpiryDate
    global slot_RepeatInstallmentAmount
    global slot_BranchName
    global slot_AssetValue
    global slot_TotalPro
    global slot_FeeAmount
    global slot_FirstInstallmentAmount
    global slot_MaturityDate
    global slot_payment_amount_choice_temp
    global slot_Schedule_Amount
    global slot_Schedule_StartDate
    global slot_logo
    global slot_deferred_sale_price
    global slot_expenses_percentage
    global slot_bypass_review
    global slot_review_service_res
    global slot_abort
    global slot_FinnOneAPSID
    global slot_OldApplicationID
    global slot_txn_ref_num
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_BulkPurchaseReceiptNumber
    global slot_BulkPurchaseRemainingBalance
    global slot_BulkPurchaseExpiryDate
    global slot_AssetValue
    global slot_TotalPro
    global slot_FeeAmount
    global slot_MaturityDate
    global slot_Schedule_Amount
    global slot_Schedule_StartDate
    global slot_expenses_percentage
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_deferred_sale_price
    global slot_review_service_res
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_abort
    global slot_1414_abort
    global slot_txn_log_to_producer
    global slot_review_service_res
    global slot_review_counter_offer_details
    global slot_payment_amount_choice_temp
    global slot_TotalPro
    global slot_abort
    global slot_1414_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_TotalPro
    global slot_abort
    global slot_1414_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_1414_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_sia_initiation_channel
    global slot_sia_initiation_channel
    global slot_sia_initiation_channel
    global slot_statuscode
    global slot_sia_initiation_channel
    if slot_bypass_review == "yes":
        slot_review_service_res = """<?xml version="1.0" encoding="UTF-8"?>\n
    <soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/CompositeService2/PFPostTransfer</wsa:Action>
            <wsa:MessageID>urn:9007210e-16c5-11f0-b7f3-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">006Cbuy2ZFoDg^T_I9k3yf00EGb30003^G
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">1254526778
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">51032659
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000PO^YgE8Dg^T_I9w0yf1bxGRU0005Zd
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
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
                xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
                xmlns:ns38="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation"
                xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java"
                xmlns:xsd="http://www.w3.org/2001/XMLSchema"
                xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
                <inp1:MessageResponseHeader>
                    <ns1:ServiceId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1414
                    </ns1:ServiceId>
                    <ns1:ServiceRequestorId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
                    </ns1:ServiceRequestorId>
                    <ns1:ServiceProviderId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
                    </ns1:ServiceProviderId>
                    <ns1:RequestID
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1744369795644
                    </ns1:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
                    </Language>
                    <ns1:TimeStamp
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20250411
                    </ns1:TimeStamp>
                    <ns1:RequestLifeCycleStage
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
                    </ns1:RequestLifeCycleStage>
                    <ns1:MessageStatus
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
                    </ns1:MessageStatus>
                </inp1:MessageResponseHeader>
                <inp1:MessageResponseBody>
                    <inp1:CRATRating/>
                    <inp1:CRMCaseCreated/>
                    <inp1:StatusCode>LOS28</inp1:StatusCode>
                    <inp1:StatusDescription>Success!</inp1:StatusDescription>
                    <inp1:IsCustomerConsent/>
                    <inp1:OTPRequired>Y</inp1:OTPRequired>
                    <inp1:SecurityQuestionRequired>N</inp1:SecurityQuestionRequired>
                    <inp1:AECBValidationStatus>S</inp1:AECBValidationStatus>
                    <inp1:AECBScore/>
                    <inp1:CustomerAffordabilityDetails>
                        <inp1:CustomerExpensesMinThreshold>
                            <inp1:MonthlyFoodExpenses>160</inp1:MonthlyFoodExpenses>
                            <inp1:AvgHealthcareExpenses>117</inp1:AvgHealthcareExpenses>
                            <inp1:TravelExpenses>21</inp1:TravelExpenses>
                            <inp1:InsuranceTakafulExpenses>0</inp1:InsuranceTakafulExpenses>
                            <inp1:UtilityInternetMobileCosts>10</inp1:UtilityInternetMobileCosts>
                            <inp1:OthersExpectedExpenses>63</inp1:OthersExpectedExpenses>
                            <inp1:MiscellaneousExpenses>1</inp1:MiscellaneousExpenses>
                            <inp1:HousingRentExpenses>2000</inp1:HousingRentExpenses>
                            <inp1:PropertyTaxes/>
                            <inp1:WagesPaidDomesticWorkers>500</inp1:WagesPaidDomesticWorkers>
                            <inp1:AverageEducationExpenses>240</inp1:AverageEducationExpenses>
                            <inp1:ChildSpousalExpenses/>
                            <inp1:CostMaintenanceServices>200</inp1:CostMaintenanceServices>
                        </inp1:CustomerExpensesMinThreshold>
                        <inp1:CustomerExpensesAvgThreshold>
                            <inp1:MonthlyFoodExpenses>1203</inp1:MonthlyFoodExpenses>
                            <inp1:AvgHealthcareExpenses>716</inp1:AvgHealthcareExpenses>
                            <inp1:TravelExpenses>1537</inp1:TravelExpenses>
                            <inp1:InsuranceTakafulExpenses>501</inp1:InsuranceTakafulExpenses>
                            <inp1:UtilityInternetMobileCosts>825</inp1:UtilityInternetMobileCosts>
                            <inp1:OthersExpectedExpenses>3466</inp1:OthersExpectedExpenses>
                            <inp1:MiscellaneousExpenses>401</inp1:MiscellaneousExpenses>
                            <inp1:HousingRentExpenses>20000</inp1:HousingRentExpenses>
                            <inp1:PropertyTaxes/>
                            <inp1:WagesPaidDomesticWorkers>5000</inp1:WagesPaidDomesticWorkers>
                            <inp1:AverageEducationExpenses>2400</inp1:AverageEducationExpenses>
                            <inp1:ChildSpousalExpenses/>
                            <inp1:CostMaintenanceServices>2000</inp1:CostMaintenanceServices>
                        </inp1:CustomerExpensesAvgThreshold>
                        <inp1:AffordPercentage>31.9</inp1:AffordPercentage>
                    </inp1:CustomerAffordabilityDetails>
                    <inp1:PostTransferResDetails
                        xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/sp/ValidateCustomerAtFinnOne"
                        xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"
                        xmlns:ns4="http://xmlns.oracle.com/pcbpel/adapter/db/NationalBondsApplication/PFPostTransferServiceComposite/ValidateCustomerAtFinnOne">
                        <inp1:OldApplicationID>70000010</inp1:OldApplicationID>
                        <inp1:ProductID>SUKMUR</inp1:ProductID>
                        <inp1:NBCTransactionReferenceNumber>400001319830</inp1:NBCTransactionReferenceNumber>
                        <inp1:BankReferenceNumber>70000239</inp1:BankReferenceNumber>
                        <inp1:SukukStartSerialNumber>SUK/XFC056547</inp1:SukukStartSerialNumber>
                        <inp1:SukukEndSerialNumber>SUK/XFC057546</inp1:SukukEndSerialNumber>
                        <inp1:SukukNumber>1000</inp1:SukukNumber>
                        <inp1:SukukCertificate/>
                        <inp1:TransactionDateTime>4/11/2025 3:10:22 PM</inp1:TransactionDateTime>
                        <inp1:BulkPurchaseReceiptNumber>000018933</inp1:BulkPurchaseReceiptNumber>
                        <inp1:BulkPurchaseRemainingBalance>425051380</inp1:BulkPurchaseRemainingBalance>
                        <inp1:BulkPurchaseExpiryDate>08/23/2022</inp1:BulkPurchaseExpiryDate>
                        <inp1:FeeAmount>520</inp1:FeeAmount>
                        <ns7:Interest
                            xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:client="http://xmlns.oracle.com/FinanceServicesApplication/GetInstallmentComposite/GetInstallmentServiceAPIBpel"
                            xmlns:inp2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails"
                            xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:ns10="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
                            xmlns:ns11="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
                            xmlns:ns12="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
                            xmlns:ns13="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
                            xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
                            xmlns:ns15="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount"
                            xmlns:ns16="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CustomCommonComponents/V1/CustomCommonElementTypes"
                            xmlns:ns17="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
                            xmlns:ns18="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
                            xmlns:ns19="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation"
                            xmlns:ns20="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                            xmlns:ns21="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/RestAPIStatus/RestAPIStatus"
                            xmlns:ns22="http://xmlns.oracle.com/FinanceServicesApplication/GetLoanScheduleDetailsComposite/GetLoanScheduleDetailsServiceAPIBpel"
                            xmlns:ns23="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation"
                            xmlns:ns24="http://xmlns.oracle.com/FinanceServiceApplication/GetAnnualProfitRateComposite/GetAnnualProfitRateServiceAPIBpel"
                            xmlns:ns25="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAnnualProfitRateServiceAPI"
                            xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
                            xmlns:ns4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
                            xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
                            xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
                            xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                            xmlns:ns8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
                            xmlns:ns9="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
                            xmlns:plnk="http://docs.oasis-open.org/wsbpel/2.0/plnktype"
                            xmlns:tns="http://xmlns.oracle.com/FinanceServiceApplication/GetInstallmentDetailsServiceComposite/GetInstallmentDetailsBpel"
                            xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/">
                            <ns7:InterestComp>MOR_PFT</ns7:InterestComp>
                            <ns7:Waiver/>
                            <ns7:InterestBasis>6</ns7:InterestBasis>
                            <ns7:IntRate>16</ns7:IntRate>
                            <ns7:IntRateCode/>
                            <ns7:Intspread/>
                        </ns7:Interest>
                        <ns7:Schedule
                            xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:client="http://xmlns.oracle.com/FinanceServicesApplication/GetInstallmentComposite/GetInstallmentServiceAPIBpel"
                            xmlns:inp2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails"
                            xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:ns10="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
                            xmlns:ns11="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
                            xmlns:ns12="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
                            xmlns:ns13="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
                            xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
                            xmlns:ns15="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount"
                            xmlns:ns16="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CustomCommonComponents/V1/CustomCommonElementTypes"
                            xmlns:ns17="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
                            xmlns:ns18="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
                            xmlns:ns19="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation"
                            xmlns:ns20="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                            xmlns:ns21="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/RestAPIStatus/RestAPIStatus"
                            xmlns:ns22="http://xmlns.oracle.com/FinanceServicesApplication/GetLoanScheduleDetailsComposite/GetLoanScheduleDetailsServiceAPIBpel"
                            xmlns:ns23="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation"
                            xmlns:ns24="http://xmlns.oracle.com/FinanceServiceApplication/GetAnnualProfitRateComposite/GetAnnualProfitRateServiceAPIBpel"
                            xmlns:ns25="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAnnualProfitRateServiceAPI"
                            xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
                            xmlns:ns4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
                            xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
                            xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
                            xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                            xmlns:ns8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
                            xmlns:ns9="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
                            xmlns:plnk="http://docs.oasis-open.org/wsbpel/2.0/plnktype"
                            xmlns:tns="http://xmlns.oracle.com/FinanceServiceApplication/GetInstallmentDetailsServiceComposite/GetInstallmentDetailsBpel"
                            xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/">
                            <ns7:SComp>PRINCIPAL</ns7:SComp>
                            <ns7:Schedule_Type>P</ns7:Schedule_Type>
                            <ns7:Frequency>M</ns7:Frequency>
                            <ns7:Freq_Unit>1</ns7:Freq_Unit>
                            <ns7:Amount>10000</ns7:Amount>
                            <ns7:StartDate>20250415</ns7:StartDate>
                            <ns7:No_Of_Schd>0</ns7:No_Of_Schd>
                        </ns7:Schedule>
                        <ns0:PS_Details
                            xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:client="http://xmlns.oracle.com/FinanceServicesApplication/GetInstallmentComposite/GetInstallmentServiceAPIBpel"
                            xmlns:inp2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails"
                            xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:ns10="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
                            xmlns:ns11="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
                            xmlns:ns12="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
                            xmlns:ns13="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
                            xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
                            xmlns:ns15="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount"
                            xmlns:ns16="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CustomCommonComponents/V1/CustomCommonElementTypes"
                            xmlns:ns17="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
                            xmlns:ns18="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
                            xmlns:ns19="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation"
                            xmlns:ns20="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                            xmlns:ns21="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/RestAPIStatus/RestAPIStatus"
                            xmlns:ns22="http://xmlns.oracle.com/FinanceServicesApplication/GetLoanScheduleDetailsComposite/GetLoanScheduleDetailsServiceAPIBpel"
                            xmlns:ns23="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation"
                            xmlns:ns24="http://xmlns.oracle.com/FinanceServiceApplication/GetAnnualProfitRateComposite/GetAnnualProfitRateServiceAPIBpel"
                            xmlns:ns25="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAnnualProfitRateServiceAPI"
                            xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
                            xmlns:ns4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
                            xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
                            xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
                            xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                            xmlns:ns8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
                            xmlns:ns9="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
                            xmlns:plnk="http://docs.oasis-open.org/wsbpel/2.0/plnktype"
                            xmlns:tns="http://xmlns.oracle.com/FinanceServiceApplication/GetInstallmentDetailsServiceComposite/GetInstallmentDetailsBpel"
                            xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/">
                            <ns0:Prin>10000</ns0:Prin>
                            <ns0:EMI>10200</ns0:EMI>
                            <ns0:Charge/>
                            <ns0:Profit>200</ns0:Profit>
                            <ns0:DueDate>15-APR-2025</ns0:DueDate>
                        </ns0:PS_Details>
                        <ns7:Reply_PSCalc
                            xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:client="http://xmlns.oracle.com/FinanceServicesApplication/GetInstallmentComposite/GetInstallmentServiceAPIBpel"
                            xmlns:inp2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/FaultDetails"
                            xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                            xmlns:ns10="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
                            xmlns:ns11="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation"
                            xmlns:ns12="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
                            xmlns:ns13="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation"
                            xmlns:ns14="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
                            xmlns:ns15="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount"
                            xmlns:ns16="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CustomCommonComponents/V1/CustomCommonElementTypes"
                            xmlns:ns17="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
                            xmlns:ns18="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation"
                            xmlns:ns19="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation"
                            xmlns:ns20="http://schemas.xmlsoap.org/ws/2003/05/partner-link/"
                            xmlns:ns21="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/RestAPIStatus/RestAPIStatus"
                            xmlns:ns22="http://xmlns.oracle.com/FinanceServicesApplication/GetLoanScheduleDetailsComposite/GetLoanScheduleDetailsServiceAPIBpel"
                            xmlns:ns23="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/BiometricInformation"
                            xmlns:ns24="http://xmlns.oracle.com/FinanceServiceApplication/GetAnnualProfitRateComposite/GetAnnualProfitRateServiceAPIBpel"
                            xmlns:ns25="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAnnualProfitRateServiceAPI"
                            xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
                            xmlns:ns4="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation"
                            xmlns:ns5="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
                            xmlns:ns6="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus"
                            xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                            xmlns:ns8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation"
                            xmlns:ns9="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
                            xmlns:plnk="http://docs.oasis-open.org/wsbpel/2.0/plnktype"
                            xmlns:tns="http://xmlns.oracle.com/FinanceServiceApplication/GetInstallmentDetailsServiceComposite/GetInstallmentDetailsBpel"
                            xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/">
                            <ns15:FinanceAccountInformation>
                                <ns15:LoanDetailsContractSummary>
                                    <ns15:AssetValue>10000</ns15:AssetValue>
                                    <ns0:MaturityDate>15-APR-2025</ns0:MaturityDate>
                                    <ns15:Tenor>1</ns15:Tenor>
                                    <ns15:DisbursedDate/>
                                    <ns15:DisbursedEndDate/>
                                    <ns15:DisbursedTransType/>
                                    <ns15:MainCost>0</ns15:MainCost>
                                    <ns15:DownPayer/>
                                    <ns15:DownPaymentAmount>0</ns15:DownPaymentAmount>
                                    <ns15:FirstInstallmentCharge/>
                                    <ns15:InstallmentAmount>0</ns15:InstallmentAmount>
                                    <ns15:FinanceStartDate>11-APR-2025</ns15:FinanceStartDate>
                                    <ns15:FirstInstructedUser>15-APR-25</ns15:FirstInstructedUser>
                                    <ns15:StatementFlag/>
                                    <ns15:StatementAmount>0</ns15:StatementAmount>
                                    <ns15:ProfitAmtCalcBasis/>
                                    <ns15:SugrFrequency/>
                                    <ns15:CugrPer>0</ns15:CugrPer>
                                    <ns15:CugrFrequency/>
                                    <ns15:GrRate/>
                                    <ns15:SugrPer>0</ns15:SugrPer>
                                    <ns15:GRFlag/>
                                    <ns15:TKFlag/>
                                    <ns15:TKPer/>
                                    <ns15:TKCalcMode/>
                                    <ns15:TKCOBOR/>
                                    <ns15:TKAverageTenor/>
                                    <ns15:WakaRefNo/>
                                    <ns15:WakStartDate/>
                                    <ns15:CapCharge/>
                                    <ns15:Sch_Recomp_Irr>N</ns15:Sch_Recomp_Irr>
                                    <ns15:FlRate/>
                                    <ns15:ProSpread/>
                                    <ns15:ProPay>
                                        <ns15:ProAmt>200</ns15:ProAmt>
                                        <ns15:ProRate>16</ns15:ProRate>
                                        <ns15:ProBasis/>
                                    </ns15:ProPay>
                                    <ns15:Balance>
                                        <ns15:BalanceFlag/>
                                        <ns15:BalancePercentage/>
                                        <ns15:BalanceAmount>0</ns15:BalanceAmount>
                                        <ns15:BalanceRoll/>
                                        <ns15:BalanceRollFrequency/>
                                    </ns15:Balance>
                                    <ns15:ForeignExchange>
                                        <ns15:ExchangeRate/>
                                        <ns15:ExchangeTenor/>
                                        <ns15:ExchangeUnit/>
                                    </ns15:ForeignExchange>
                                </ns15:LoanDetailsContractSummary>
                            </ns15:FinanceAccountInformation>
                        </ns7:Reply_PSCalc>
                        <inp1:XREF>DPA1744369795644</inp1:XREF>
                        <inp1:FlexcubeContractReferenceNo>AA25101BFTLW</inp1:FlexcubeContractReferenceNo>
                        <inp1:VersionNo/>
                        <inp1:ProStartDate/>
                        <inp1:FirstInstallmentAmount>10200</inp1:FirstInstallmentAmount>
                        <inp1:RepeatInstallmentAmount>10200</inp1:RepeatInstallmentAmount>
                        <inp1:LastBalanceAmount>0</inp1:LastBalanceAmount>
                        <inp1:BalanceRolloutAmount/>
                        <inp1:TotalPro>200.00</inp1:TotalPro>
                        <inp1:FinanacePro>200.00</inp1:FinanacePro>
                        <inp1:BalancePro/>
                        <inp1:RolloutPro/>
                        <inp1:Irr/>
                        <inp1:EquiFlatRate>16</inp1:EquiFlatRate>
                        <inp1:MaturityDate>15-APR-2025</inp1:MaturityDate>
                        <inp1:ValidutyDate>15-APR-2025</inp1:ValidutyDate>
                        <inp1:EmployerID/>
                        <inp1:EmployerDesc>ABU DHABI PORTS COMPANY PJSC</inp1:EmployerDesc>
                        <inp1:LOSUserID>DPAUSER</inp1:LOSUserID>
                        <inp1:PFProfitRate>16</inp1:PFProfitRate>
                        <inp1:BranchName>Main Branch</inp1:BranchName>
                    </inp1:PostTransferResDetails>
                </inp1:MessageResponseBody>
            </PFPostTransferResponse>
        </env:Body>
    </soapenv:Envelope>"""
    
    
    import json
    import base64
    import math
    response_review_ser=replace_nulls(xml_to_dict(slot_review_service_res))
    slot_abort = "yes"
    
    slot_abort = "yes"
    slot_FinnOneAPSID = ""
    slot_OldApplicationID = ""
    slot_txn_ref_num = ""
    slot_SukukStartSerialNumber = ""
    slot_SukukEndSerialNumber = ""
    slot_SukukNumber = ""
    slot_BulkPurchaseReceiptNumber = ""
    slot_BulkPurchaseRemainingBalance = ""
    slot_BulkPurchaseExpiryDate = ""
    slot_RepeatInstallmentAmount = ""
    slot_BranchName = ""
    slot_AssetValue = ""
    slot_TotalPro = ""
    slot_FeeAmount = ""
    slot_FirstInstallmentAmount = ""
    slot_MaturityDate = ""
    slot_payment_amount_choice_temp = ""
    slot_Schedule_Amount = ""
    slot_Schedule_StartDate = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    slot_deferred_sale_price = ""
    slot_expenses_percentage = ""
    
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "200":
        slot_abort = "no"
        
        
        slot_FinnOneAPSID = get_value_of(response_review_ser,"PostTransferResDetails").get("BankReferenceNumber")
        slot_OldApplicationID = get_value_of(response_review_ser,"PostTransferResDetails").get("OldApplicationID")
        slot_txn_ref_num = get_value_of(response_review_ser,"PostTransferResDetails").get("NBCTransactionReferenceNumber")
        slot_SukukStartSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukStartSerialNumber")
        slot_SukukEndSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukEndSerialNumber")
        slot_SukukNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukNumber")
        slot_BulkPurchaseReceiptNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseReceiptNumber")
        slot_BulkPurchaseRemainingBalance = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseRemainingBalance")
        slot_BulkPurchaseExpiryDate = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseExpiryDate")
        # # slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount")
        # slot_BranchName = get_value_of(response_review_ser,"PostTransferResDetails").get("BranchName")
        slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue")
        slot_TotalPro = get_value_of(response_review_ser,"PostTransferResDetails").get("TotalPro")
        slot_FeeAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FeeAmount")
        # # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
        # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount")
        # slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
        # slot_profitrate = get_value_of(response_review_ser,"PostTransferResDetails").get("PFProfitRate")
        slot_MaturityDate = datetime.strptime(get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate"), '%d-%b-%Y').strftime('%d/%m/%Y')
        # # slot_review_counter_offer_details = get_value_of(response_review_ser, "OfferDetails") if type(get_value_of(response_review_ser, "OfferDetails")) == list else [get_value_of(response_review_ser, "OfferDetails")]
        slot_Schedule_Amount = get_value_of(response_review_ser,"PostTransferResDetails").get("Schedule").get("Amount")
        slot_Schedule_StartDate = get_value_of(response_review_ser,"PostTransferResDetails").get("Schedule").get("StartDate")
        slot_expenses_percentage = get_value_of(response_review_ser,"CustomerAffordabilityDetails").get("AffordPercentage")
        slot_review_counter_offer_details = get_element_from_dict(remove_namespace(slot_review_service_res), "OfferDetails")
        if slot_review_counter_offer_details:
            slot_payment_amount_choice_temp = get_element_from_dict(slot_review_counter_offer_details, "OutstandingLimit")
        else:
            slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
    
        slot_deferred_sale_price = (float(slot_payment_amount_choice_temp) if slot_payment_amount_choice_temp else 0.0) + ( float(slot_TotalPro) if slot_TotalPro else 0.0 )
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_abort = slot_1414_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","AECB Consent Rejection" + f" :  {slot_sia_initiation_channel}")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") in ["LOS80", "LOS70", "LOS90"]:
        slot_abort = "los80"
        slot_1414_abort = "los80"
        slot_msg = "We regret to inform, we are unable to offer you financing at this point of time"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Review Auto Reject" + f" :  {slot_sia_initiation_channel}")    
    
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS28":
        slot_abort = "yes"
        slot_1414_abort = "yes"
        slot_msg = "Based on your credit score & external liabilities, we are currently unable to extend this offer to you."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","LOS28 - DSR Limit Exceeded" + f" :  {slot_sia_initiation_channel}")
    
    else:
        slot_abort = slot_1414_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"SIA Review API Invalid Response StatusCode - {slot_statuscode}" + f" :  {slot_sia_initiation_channel}")
        # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF Review API Invalid Response")
