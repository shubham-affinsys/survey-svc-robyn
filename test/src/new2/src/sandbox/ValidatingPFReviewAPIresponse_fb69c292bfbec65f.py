def run():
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
    global slot_logo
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
    global slot_BranchName
    global slot_AssetValue
    global slot_TotalPro
    global slot_FeeAmount
    global slot_FirstInstallmentAmount
    global slot_profitrate
    global slot_RepeatInstallmentAmount
    global slot_MaturityDate
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_review_service_res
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
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_abort
    global slot_txn_log_to_producer
    global slot_review_service_res
    global slot_review_counter_offer_details
    global channel_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_payment_amount_choice
    global channel_id
    global channel_id
    """slot_review_service_res =<PFPostTransferResponse
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:wsa="http://www.w3.org/2005/08/addressing"
        xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageResponseHeader>
            <ns1:ServiceId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1427
            </ns1:ServiceId>
            <ns1:ServiceRequestorId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA
            </ns1:ServiceRequestorId>
            <ns1:ServiceProviderId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
            </ns1:ServiceProviderId>
            <ns1:RequestID
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000008381615
            </ns1:RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
            </Language>
            <ns1:TimeStamp
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220627
            </ns1:TimeStamp>
            <ns1:RequestLifeCycleStage
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
            </ns1:RequestLifeCycleStage>
            <ns1:MessageStatus
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
            </ns1:MessageStatus>
        </MessageResponseHeader>
        <MessageResponseBody>
            <CRATRating/>
            <CRMCaseCreated/>
            <StatusCode>200</StatusCode>
            <StatusDescription>Success!</StatusDescription>
            <IsCustomerConsent/>
            <OTPRequired>Y</OTPRequired>
            <SecurityQuestionRequired>N</SecurityQuestionRequired>
            <AECBValidationStatus>S</AECBValidationStatus>
            <AECBScore>690</AECBScore>
            <CustomerAffordabilityDetails>
                <CustomerExpensesMinThreshold>
                    <MonthlyFoodExpenses>128</MonthlyFoodExpenses>
                    <AvgHealthcareExpenses>59</AvgHealthcareExpenses>
                    <TravelExpenses>40</TravelExpenses>
                    <InsuranceTakafulExpenses>2</InsuranceTakafulExpenses>
                    <UtilityInternetMobileCosts>15</UtilityInternetMobileCosts>
                    <OthersExpectedExpenses>77</OthersExpectedExpenses>
                    <MiscellaneousExpenses>5</MiscellaneousExpenses>
                    <HousingRentExpenses/>
                    <PropertyTaxes/>
                    <WagesPaidDomesticWorkers/>
                    <AverageEducationExpenses/>
                    <ChildSpousalExpenses/>
                    <CostMaintenanceServices/>
                </CustomerExpensesMinThreshold>
                <CustomerExpensesAvgThreshold>
                    <MonthlyFoodExpenses>991</MonthlyFoodExpenses>
                    <AvgHealthcareExpenses>414</AvgHealthcareExpenses>
                    <TravelExpenses>792</TravelExpenses>
                    <InsuranceTakafulExpenses>446</InsuranceTakafulExpenses>
                    <UtilityInternetMobileCosts>645</UtilityInternetMobileCosts>
                    <OthersExpectedExpenses>1581</OthersExpectedExpenses>
                    <MiscellaneousExpenses>301</MiscellaneousExpenses>
                    <HousingRentExpenses/>
                    <PropertyTaxes/>
                    <WagesPaidDomesticWorkers/>
                    <AverageEducationExpenses/>
                    <ChildSpousalExpenses/>
                    <CostMaintenanceServices/>
                </CustomerExpensesAvgThreshold>
            </CustomerAffordabilityDetails>
            <PostTransferResDetails
                xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/sp/ValidateCustomerAtFinnOne"
                xmlns:ns4="http://xmlns.oracle.com/pcbpel/adapter/db/NationalBondsApplication/PFPostTransferServiceComposite/ValidateCustomerAtFinnOne"
                xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension">
                <OldApplicationID>4007408</OldApplicationID>
                <ProductID>SUKMURLC</ProductID>
                <NBCTransactionReferenceNumber>400000917910</NBCTransactionReferenceNumber>
                <BankReferenceNumber>7159834</BankReferenceNumber>
                <SukukStartSerialNumber>SUK/KTL329026</SukukStartSerialNumber>
                <SukukEndSerialNumber>SUK/KTL342165</SukukEndSerialNumber>
                <SukukNumber>13140</SukukNumber>
                <SukukCertificate/>
                <TransactionDateTime>6/27/2022 4:06:31 PM</TransactionDateTime>
                <BulkPurchaseReceiptNumber>000017009</BulkPurchaseReceiptNumber>
                <BulkPurchaseRemainingBalance>8438940</BulkPurchaseRemainingBalance>
                <BulkPurchaseExpiryDate>04/20/2018</BulkPurchaseExpiryDate>
                <FeeAmount>1520</FeeAmount>
                <ns94:Interest
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:InterestComp>MOR_PFT</ns94:InterestComp>
                    <ns94:Waiver>N</ns94:Waiver>
                    <ns94:InterestBasis>6</ns94:InterestBasis>
                    <ns94:IntRate>7.5</ns94:IntRate>
                    <ns94:IntRateCode/>
                    <ns94:Intspread>0</ns94:Intspread>
                    <ns94:FlatAmount/>
                    <ns94:AQRDAMT/>
                    <ns94:BORLENIND>L</ns94:BORLENIND>
                    <ns94:CONVSTAT>P</ns94:CONVSTAT>
                    <ns94:MaxRate/>
                    <ns94:MinRate/>
                    <ns94:No_Unit>0</ns94:No_Unit>
                    <ns94:RTCALCTYP>U</ns94:RTCALCTYP>
                    <ns94:RTCDUSE>P</ns94:RTCDUSE>
                    <ns94:RTTYPE>X</ns94:RTTYPE>
                    <ns94:RETENOR>0</ns94:RETENOR>
                    <ns94:UNT>D</ns94:UNT>
                </ns94:Interest>
                <ns94:Interest
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:InterestComp>MOR_PFT_GR</ns94:InterestComp>
                    <ns94:Waiver>N</ns94:Waiver>
                    <ns94:InterestBasis>6</ns94:InterestBasis>
                    <ns94:IntRate>0</ns94:IntRate>
                    <ns94:IntRateCode/>
                    <ns94:Intspread>0</ns94:Intspread>
                    <ns94:FlatAmount>0</ns94:FlatAmount>
                    <ns94:AQRDAMT/>
                    <ns94:BORLENIND>L</ns94:BORLENIND>
                    <ns94:CONVSTAT>P</ns94:CONVSTAT>
                    <ns94:MaxRate/>
                    <ns94:MinRate/>
                    <ns94:No_Unit>0</ns94:No_Unit>
                    <ns94:RTCALCTYP>U</ns94:RTCALCTYP>
                    <ns94:RTCDUSE>P</ns94:RTCDUSE>
                    <ns94:RTTYPE>S</ns94:RTTYPE>
                    <ns94:RETENOR>0</ns94:RETENOR>
                    <ns94:UNT>D</ns94:UNT>
                </ns94:Interest>
                <ns94:Interest
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:InterestComp>MOR_PFT_MD</ns94:InterestComp>
                    <ns94:Waiver>N</ns94:Waiver>
                    <ns94:InterestBasis>6</ns94:InterestBasis>
                    <ns94:IntRate>0</ns94:IntRate>
                    <ns94:IntRateCode/>
                    <ns94:Intspread>0</ns94:Intspread>
                    <ns94:FlatAmount>0</ns94:FlatAmount>
                    <ns94:AQRDAMT/>
                    <ns94:BORLENIND>L</ns94:BORLENIND>
                    <ns94:CONVSTAT>P</ns94:CONVSTAT>
                    <ns94:MaxRate/>
                    <ns94:MinRate/>
                    <ns94:No_Unit>0</ns94:No_Unit>
                    <ns94:RTCALCTYP>U</ns94:RTCALCTYP>
                    <ns94:RTCDUSE>P</ns94:RTCDUSE>
                    <ns94:RTTYPE>S</ns94:RTTYPE>
                    <ns94:RETENOR>0</ns94:RETENOR>
                    <ns94:UNT>D</ns94:UNT>
                </ns94:Interest>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>M</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount/>
                    <ns94:StartDate>20220827</ns94:StartDate>
                    <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>B</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount/>
                    <ns94:StartDate>20230727</ns94:StartDate>
                    <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT_GR</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>M</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>0</ns94:Amount>
                    <ns94:StartDate>20220827</ns94:StartDate>
                    <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT_GR</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>B</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>0</ns94:Amount>
                    <ns94:StartDate>20230727</ns94:StartDate>
                    <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT_MD</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>M</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>0</ns94:Amount>
                    <ns94:StartDate>20220827</ns94:StartDate>
                    <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>MOR_PFT_MD</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>B</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>0</ns94:Amount>
                    <ns94:StartDate>20230727</ns94:StartDate>
                    <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>PRINCIPAL</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>M</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>10950</ns94:Amount>
                    <ns94:StartDate>20220827</ns94:StartDate>
                    <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
                </ns94:Schedule>
                <ns94:Schedule
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns94:SComp>PRINCIPAL</ns94:SComp>
                    <ns94:Schedule_Type>P</ns94:Schedule_Type>
                    <ns94:Frequency>B</ns94:Frequency>
                    <ns94:Freq_Unit>1</ns94:Freq_Unit>
                    <ns94:Amount>10950</ns94:Amount>
                    <ns94:StartDate>20230727</ns94:StartDate>
                    <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
                </ns94:Schedule>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10195</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>1241</Profit>
                    <DueDate>27-AUG-2022</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10666</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>770</Profit>
                    <DueDate>27-SEP-2022</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10756</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>680</Profit>
                    <DueDate>27-OCT-2022</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10802</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>634</Profit>
                    <DueDate>27-NOV-2022</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10889</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>547</Profit>
                    <DueDate>27-DEC-2022</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>10940</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>496</Profit>
                    <DueDate>27-JAN-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11009</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>427</Profit>
                    <DueDate>27-FEB-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11114</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>322</Profit>
                    <DueDate>27-MAR-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11150</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>286</Profit>
                    <DueDate>27-APR-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11228</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>208</Profit>
                    <DueDate>27-MAY-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11292</Prin>
                    <EMI>11436</EMI>
                    <Charge></Charge>
                    <Profit>144</Profit>
                    <DueDate>27-JUN-2023</DueDate>
                </PS_Details>
                <PS_Details
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <Prin>11359</Prin>
                    <EMI>11428</EMI>
                    <Charge></Charge>
                    <Profit>69</Profit>
                    <DueDate>27-JUL-2023</DueDate>
                </PS_Details>
                <ns94:Reply_PSCalc
                    xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation"
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails"
                    xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                    <ns93:FinanceAccountInformation
                        xmlns:ns93="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
                        <ns93:LoanDetailsContractSummary>
                            <ns93:AssetValue>131400</ns93:AssetValue>
                            <ns93:MaturityDate>27-JUL-2023</ns93:MaturityDate>
                            <ns93:Tenor>395</ns93:Tenor>
                            <ns93:DisbursedDate/>
                            <ns93:DisbursedEndDate/>
                            <ns93:DisbursedTransType/>
                            <ns93:MainCost>0</ns93:MainCost>
                            <ns93:DownPayer/>
                            <ns93:DownPaymentAmount>0</ns93:DownPaymentAmount>
                            <ns93:FirstInstallmentCharge>0</ns93:FirstInstallmentCharge>
                            <ns93:InstallmentAmount>0</ns93:InstallmentAmount>
                            <ns93:FinanceStartDate>27-JUN-2022</ns93:FinanceStartDate>
                            <ns93:FirstInstructedUser>27-AUG-22</ns93:FirstInstructedUser>
                            <ns93:StatementFlag>N</ns93:StatementFlag>
                            <ns93:StatementAmount/>
                            <ns93:ProfitAmtCalcBasis>0</ns93:ProfitAmtCalcBasis>
                            <ns93:SugrFrequency>D</ns93:SugrFrequency>
                            <ns93:CugrPer>15</ns93:CugrPer>
                            <ns93:CugrFrequency>D</ns93:CugrFrequency>
                            <ns93:GrRate>7.5</ns93:GrRate>
                            <ns93:SugrPer>15</ns93:SugrPer>
                            <ns93:GRFlag>Y</ns93:GRFlag>
                            <ns93:TKFlag>N</ns93:TKFlag>
                            <ns93:TKPer/>
                            <ns93:TKCalcMode>N</ns93:TKCalcMode>
                            <ns93:TKCOBOR/>
                            <ns93:TKAverageTenor/>
                            <ns93:WakaRefNo/>
                            <ns93:WakStartDate/>
                            <ns93:CapCharge/>
                            <ns93:Sch_Recomp_Irr>Y</ns93:Sch_Recomp_Irr>
                            <ns93:FlRate/>
                            <ns93:ProSpread/>
                            <ns93:ProPay>
                                <ns93:ProAmt/>
                                <ns93:ProRate>7.5</ns93:ProRate>
                                <ns93:ProBasis>6</ns93:ProBasis>
                            </ns93:ProPay>
                            <ns93:Balance>
                                <ns93:BalanceFlag>N</ns93:BalanceFlag>
                                <ns93:BalancePercentage/>
                                <ns93:BalanceAmount>0</ns93:BalanceAmount>
                                <ns93:BalanceRoll/>
                                <ns93:BalanceRollFrequency/>
                            </ns93:Balance>
                            <ns93:ForeignExchange>
                                <ns93:ExchangeRate/>
                                <ns93:ExchangeTenor/>
                                <ns93:ExchangeUnit/>
                            </ns93:ForeignExchange>
                        </ns93:LoanDetailsContractSummary>
                    </ns93:FinanceAccountInformation>
                </ns94:Reply_PSCalc>
                <XREF>MBA0000008381615</XREF>
                <FlexcubeContractReferenceNo>062MO678749799</FlexcubeContractReferenceNo>
                <VersionNo>1</VersionNo>
                <ProStartDate>12-JUL-2022</ProStartDate>
                <FirstInstallmentAmount>11428</FirstInstallmentAmount>
                <RepeatInstallmentAmount>11436</RepeatInstallmentAmount>
                <LastBalanceAmount>0</LastBalanceAmount>
                <BalanceRolloutAmount>0</BalanceRolloutAmount>
                <TotalPro>5824</TotalPro>
                <FinanacePro>5824</FinanacePro>
                <BalancePro>NULL</BalancePro>
                <RolloutPro>NULL</RolloutPro>
                <Irr>7.742</Irr>
                <EquiFlatRate>7.742</EquiFlatRate>
                <MaturityDate>27-JUL-2023</MaturityDate>
                <ValidutyDate>27-JUN-2022</ValidutyDate>
                <EmployerID>1357</EmployerID>
                <EmployerDesc>UAE Armed Forces. General Head Quarters</EmployerDesc>
                <LOSUserID>MBUSER</LOSUserID>
                <Reserved2>131400</Reserved2>
                <BranchName>Main Branch</BranchName>
            </PostTransferResDetails>
            <OfferDetails>
                <PersonalLC>
                    <LiabConsolidation>
                        <Tenor>12</Tenor>
                        <Limit>131420</Limit>
                        <OutstandingLimit>131400</OutstandingLimit>
                        <AccountNo>062520108343801</AccountNo>
                        <ProfitRate>7.50</ProfitRate>
                    </LiabConsolidation>
                    <Channel/>
                    <SalaryDate/>
                    <availed/>
                </PersonalLC>
                <UtilizedAmount/>
                <AmountInPipeline/>
            </OfferDetails>
        </MessageResponseBody>
    </PFPostTransferResponse>
    """
    
    import json
    import base64
    import math
    response_review_ser=replace_nulls(xml_to_dict(slot_review_service_res))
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
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "200":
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
    
        slot_FinnOneAPSID = get_value_of(response_review_ser,"PostTransferResDetails").get("BankReferenceNumber")
        slot_OldApplicationID = get_value_of(response_review_ser,"PostTransferResDetails").get("OldApplicationID")
        slot_txn_ref_num = get_value_of(response_review_ser,"PostTransferResDetails").get("NBCTransactionReferenceNumber")
        slot_SukukStartSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukStartSerialNumber")
        slot_SukukEndSerialNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukEndSerialNumber")
        slot_SukukNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("SukukNumber")
        slot_BulkPurchaseReceiptNumber = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseReceiptNumber")
        slot_BulkPurchaseRemainingBalance = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseRemainingBalance")
        slot_BulkPurchaseExpiryDate = get_value_of(response_review_ser,"PostTransferResDetails").get("BulkPurchaseExpiryDate")
        # slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount")
        slot_BranchName = get_value_of(response_review_ser,"PostTransferResDetails").get("BranchName")
        slot_AssetValue = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("AssetValue")
        slot_TotalPro = get_value_of(response_review_ser,"PostTransferResDetails").get("TotalPro")
        slot_FeeAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FeeAmount")
        # slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
        slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount")
        slot_profitrate = get_value_of(response_review_ser,"PostTransferResDetails").get("PFProfitRate")
        slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount")
        slot_MaturityDate = datetime.strptime(get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate"), '%d-%b-%Y').strftime('%d/%m/%Y')
        # slot_review_counter_offer_details = get_value_of(response_review_ser, "OfferDetails") if type(get_value_of(response_review_ser, "OfferDetails")) == list else [get_value_of(response_review_ser, "OfferDetails")]
        slot_review_counter_offer_details = get_element_from_dict(remove_namespace(slot_review_service_res), "OfferDetails")
        if slot_review_counter_offer_details:
            slot_payment_amount_choice_temp = get_element_from_dict(slot_review_counter_offer_details, "OutstandingLimit")
        else:
            slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_abort = "los80"
        slot_msg = "We regret to inform, we are unable to offer you financing at this point of time"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Review Auto Reject")    
        
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF Review API Invalid Response")
    
