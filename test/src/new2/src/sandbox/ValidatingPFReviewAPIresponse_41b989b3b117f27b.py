def run():
    global slot_bypass_1434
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
    global slot_review_service_res
    global slot_Reserved1
    global slot_Reserved1
    global slot_CRATRating
    global slot_abort
    global slot_review_service_res
    global slot_Reserved1
    global slot_Reserved1
    global slot_Reserved1
    global slot_1434_abort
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
    global slot_FirstInstallmentAmount
    global slot_RepeatInstallmentAmount
    global slot_MaturityDate
    global slot_profitrate
    global slot_MaturityDate
    global slot_review_counter_offer_details
    global slot_review_counter_offer_details
    global slot_1434_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_Reserved1
    global slot_1434_abort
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
    global slot_1434_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_1434_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_1434_abort
    global slot_abort
    global slot_CRATRating
    global slot_review_counter_offer_details
    global channel_id
    global channel_id
    global slot_payment_amount_choice
    global MINIO_URL_INTERNAL
    if slot_bypass_1434:
        slot_review_service_res ="""<PFPostTransferResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageResponseHeader>
          <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1434</ns1:ServiceId>
          <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns1:ServiceRequestorId>
          <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns1:ServiceProviderId>
          <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">FBA4A68671A74AA3</ns1:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220628</ns1:TimeStamp>
          <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
          <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <CRATRating/>
          <CRMCaseCreated/>
          <StatusCode>200</StatusCode>
          <StatusDescription>Success!</StatusDescription>
          <IsCustomerConsent/>
          <OTPRequired/>
          <SecurityQuestionRequired/>
          <AECBValidationStatus>S</AECBValidationStatus>
          <AECBScore>690</AECBScore>
          <CustomerAffordabilityDetails>
             <CustomerExpensesMinThreshold>
                <MonthlyFoodExpenses>160</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>117</AvgHealthcareExpenses>
                <TravelExpenses>21</TravelExpenses>
                <InsuranceTakafulExpenses>0</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>10</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>62</OthersExpectedExpenses>
                <MiscellaneousExpenses>1</MiscellaneousExpenses>
                <HousingRentExpenses/>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers/>
                <AverageEducationExpenses/>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices/>
             </CustomerExpensesMinThreshold>
             <CustomerExpensesAvgThreshold>
                <MonthlyFoodExpenses>1203</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>716</AvgHealthcareExpenses>
                <TravelExpenses>1537</TravelExpenses>
                <InsuranceTakafulExpenses>501</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>825</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>3065</OthersExpectedExpenses>
                <MiscellaneousExpenses>401</MiscellaneousExpenses>
                <HousingRentExpenses/>
                <PropertyTaxes/>
                <WagesPaidDomesticWorkers/>
                <AverageEducationExpenses/>
                <ChildSpousalExpenses/>
                <CostMaintenanceServices/>
             </CustomerExpensesAvgThreshold>
          </CustomerAffordabilityDetails>
          <PostTransferResDetails xmlns:db="http://xmlns.oracle.com/pcbpel/adapter/db/sp/ValidateCustomerAtFinnOne" xmlns:ns4="http://xmlns.oracle.com/pcbpel/adapter/db/NationalBondsApplication/PFPostTransferServiceComposite/ValidateCustomerAtFinnOne" xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension">
             <OldApplicationID>6316699</OldApplicationID>
             <ProductID>SUKMURLC</ProductID>
             <NBCTransactionReferenceNumber>400000917926</NBCTransactionReferenceNumber>
             <BankReferenceNumber>7159851</BankReferenceNumber>
             <SukukStartSerialNumber>SUK/KTL426826</SukukStartSerialNumber>
             <SukukEndSerialNumber>SUK/KTL437238</SukukEndSerialNumber>
             <SukukNumber>10413</SukukNumber>
             <SukukCertificate/>
             <TransactionDateTime>6/28/2022 11:11:37 AM</TransactionDateTime>
             <BulkPurchaseReceiptNumber>000017009</BulkPurchaseReceiptNumber>
             <BulkPurchaseRemainingBalance>7488210</BulkPurchaseRemainingBalance>
             <BulkPurchaseExpiryDate>04/20/2018</BulkPurchaseExpiryDate>
             <FeeAmount>1050</FeeAmount>
             <ns94:Interest xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:InterestComp>MOR_PFT</ns94:InterestComp>
                <ns94:Waiver>N</ns94:Waiver>
                <ns94:InterestBasis>6</ns94:InterestBasis>
                <ns94:IntRate>8</ns94:IntRate>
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
             <ns94:Interest xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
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
             <ns94:Interest xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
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
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>M</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount/>
                <ns94:StartDate>20220827</ns94:StartDate>
                <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>B</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount/>
                <ns94:StartDate>20230727</ns94:StartDate>
                <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT_GR</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>M</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>0</ns94:Amount>
                <ns94:StartDate>20220827</ns94:StartDate>
                <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT_GR</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>B</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>0</ns94:Amount>
                <ns94:StartDate>20230727</ns94:StartDate>
                <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT_MD</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>M</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>0</ns94:Amount>
                <ns94:StartDate>20220827</ns94:StartDate>
                <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>MOR_PFT_MD</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>B</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>0</ns94:Amount>
                <ns94:StartDate>20230727</ns94:StartDate>
                <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>PRINCIPAL</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>M</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>8678</ns94:Amount>
                <ns94:StartDate>20220827</ns94:StartDate>
                <ns94:No_Of_Schd>11</ns94:No_Of_Schd>
             </ns94:Schedule>
             <ns94:Schedule xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns94:SComp>PRINCIPAL</ns94:SComp>
                <ns94:Schedule_Type>P</ns94:Schedule_Type>
                <ns94:Frequency>B</ns94:Frequency>
                <ns94:Freq_Unit>1</ns94:Freq_Unit>
                <ns94:Amount>8672</ns94:Amount>
                <ns94:StartDate>20230727</ns94:StartDate>
                <ns94:No_Of_Schd>1</ns94:No_Of_Schd>
             </ns94:Schedule>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8061</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>1026</Profit>
                <DueDate>27-AUG-2022</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8436</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>651</Profit>
                <DueDate>27-SEP-2022</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8512</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>575</Profit>
                <DueDate>27-OCT-2022</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8551</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>536</Profit>
                <DueDate>27-NOV-2022</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8624</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>463</Profit>
                <DueDate>27-DEC-2022</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8667</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>420</Profit>
                <DueDate>27-JAN-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8726</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>361</Profit>
                <DueDate>27-FEB-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8814</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>273</Profit>
                <DueDate>27-MAR-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8845</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>242</Profit>
                <DueDate>27-APR-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8911</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>176</Profit>
                <DueDate>27-MAY-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>8965</Prin>
                <EMI>9087</EMI>
                <Charge></Charge>
                <Profit>122</Profit>
                <DueDate>27-JUN-2023</DueDate>
             </PS_Details>
             <PS_Details xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <Prin>9018</Prin>
                <EMI>9077</EMI>
                <Charge></Charge>
                <Profit>59</Profit>
                <DueDate>27-JUL-2023</DueDate>
             </PS_Details>
             <ns94:Reply_PSCalc xmlns:ns94="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBO/Bank/Finance/V1/ContractCreation" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails" xmlns:tns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Finance/V1/GetInstallmentDetails">
                <ns93:FinanceAccountInformation xmlns:ns93="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
                   <ns93:LoanDetailsContractSummary>
                      <ns93:AssetValue>104130</ns93:AssetValue>
                      <ns93:MaturityDate>27-JUL-2023</ns93:MaturityDate>
                      <ns93:Tenor>394</ns93:Tenor>
                      <ns93:DisbursedDate/>
                      <ns93:DisbursedEndDate/>
                      <ns93:DisbursedTransType/>
                      <ns93:MainCost>0</ns93:MainCost>
                      <ns93:DownPayer/>
                      <ns93:DownPaymentAmount>0</ns93:DownPaymentAmount>
                      <ns93:FirstInstallmentCharge>0</ns93:FirstInstallmentCharge>
                      <ns93:InstallmentAmount>0</ns93:InstallmentAmount>
                      <ns93:FinanceStartDate>28-JUN-2022</ns93:FinanceStartDate>
                      <ns93:FirstInstructedUser>27-AUG-22</ns93:FirstInstructedUser>
                      <ns93:StatementFlag>N</ns93:StatementFlag>
                      <ns93:StatementAmount/>
                      <ns93:ProfitAmtCalcBasis>0</ns93:ProfitAmtCalcBasis>
                      <ns93:SugrFrequency>D</ns93:SugrFrequency>
                      <ns93:CugrPer>14</ns93:CugrPer>
                      <ns93:CugrFrequency>D</ns93:CugrFrequency>
                      <ns93:GrRate>8</ns93:GrRate>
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
                         <ns93:ProRate>8</ns93:ProRate>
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
             <XREF>IBR0040430708</XREF>
             <FlexcubeContractReferenceNo>004MO678749813</FlexcubeContractReferenceNo>
             <VersionNo>1</VersionNo>
             <ProStartDate>13-JUL-2022</ProStartDate>
             <FirstInstallmentAmount>9077</FirstInstallmentAmount>
             <RepeatInstallmentAmount>9087</RepeatInstallmentAmount>
             <LastBalanceAmount>0</LastBalanceAmount>
             <BalanceRolloutAmount>0</BalanceRolloutAmount>
             <TotalPro>4904</TotalPro>
             <FinanacePro>4904</FinanacePro>
             <BalancePro>NULL</BalancePro>
             <RolloutPro>NULL</RolloutPro>
             <Irr>8.278</Irr>
             <EquiFlatRate>8.278</EquiFlatRate>
             <MaturityDate>27-JUL-2023</MaturityDate>
             <ValidutyDate>28-JUN-2022</ValidutyDate>
             <EmployerID>1357</EmployerID>
             <EmployerDesc>UAE Armed Forces. General Head Quarters</EmployerDesc>
             <LOSUserID>MBUSER</LOSUserID>
             <BranchName>Main Branch</BranchName>
          </PostTransferResDetails>
       </MessageResponseBody>
    </PFPostTransferResponse>
    """
    _MINIO_URL_INTERNAL=""
    
    import json
    import base64
    import math
    from datetime import datetime
    response_review_ser=replace_nulls(xml_to_dict(slot_review_service_res))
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
    slot_logo = _MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_rejection_new.png"
    slot_LoanDetailsContractSummary={}
    slot_CRMCaseCreated = ""
    slot_CRATRating = ""
    
    print("MessageResponseBody",get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode"))
    #print("response_review_ser",response_review_ser)
    
    if get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "200":
    
        slot_Reserved1 = get_value_of(response_review_ser,"Reserved1")
        slot_Reserved1 = slot_Reserved1 if slot_Reserved1 else ""
        
        
        if slot_Reserved1 in ["AUTOREJECT","HARDREJECT"]:
            slot_1434_abort = slot_abort="ur"
            slot_msg = "Unfortunately we are not able to process our request at this point of time"
            slot_CRATRating = "ur"
            
            
        else:
            # CRAT IR Case
            if slot_Reserved1 in ["REFERAL","CPVQ","UNDQ","REFERRAL"]:
                slot_1434_abort = slot_abort = "ir"
                slot_CRATRating = "ir"
                
            # AN Case
            elif slot_Reserved1:
                slot_1434_abort = slot_abort = "no"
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
            slot_FirstInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("RepeatInstallmentAmount","0")
            slot_RepeatInstallmentAmount = get_value_of(response_review_ser,"PostTransferResDetails").get("FirstInstallmentAmount","0")
            slot_MaturityDate = get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate","")
            slot_profitrate = get_value_of(response_review_ser,"PostTransferResDetails").get("PFProfitRate")
            slot_MaturityDate = datetime.strptime(get_value_of(response_review_ser,"LoanDetailsContractSummary").get("MaturityDate"), '%d-%b-%Y').strftime('%d/%m/%Y') if slot_MaturityDate else ""
            slot_review_counter_offer_details = get_element_from_dict(response_review_ser, "OfferDetails")
            if slot_review_counter_offer_details:
                slot_payment_amount_choice_temp = get_element_from_dict(slot_review_counter_offer_details, "OutstandingLimit")
            else:
                slot_payment_amount_choice_temp = math.trunc(float(slot_payment_amount_choice))
        
        
        
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "AECBGTW0401":
        slot_1434_abort = slot_abort = "aecb_reject"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","AECB Consent Rejection")
    
    # UR Case
    elif get_value_of(response_review_ser,"MessageResponseBody").get("StatusCode") == "LOS80":
        slot_1434_abort = slot_abort = "los80"
        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Auto Reject")    
        
    else:
        slot_1434_abort = slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF STL Review API Invalid Response")
    
    
    print("slot_CRATRating ==>",slot_CRATRating)
    print("slot_abort==>",slot_abort)
