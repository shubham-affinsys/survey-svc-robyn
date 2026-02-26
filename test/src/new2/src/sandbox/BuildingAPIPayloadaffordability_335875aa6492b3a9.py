def run():
    global slot_rmn_temp
    global slot_affordability_request
    global channel_id
    global slot_FullName
    global slot_user_cif
    global slot_NationId
    global slot_FullName
    global slot_email
    global slot_rmn_temp
    global slot_FinnOneAPSID
    global slot_FinnOneAPSID
    global slot_salary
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
    global slot_correlation_id
    global channel_id
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import uuid
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    #slot_NationId = "784198718611246"
    #slot_user_cif = "8611246"
    #slot_rmn = "919304047517"
    slot_rmn_temp = "+" + channel_id
    # slot_correlation_id = str(uuid.uuid4())
    affordability_service = f"""<TransactionAlertRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6329</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IST</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <entry>
             <key>RequestID</key>
             <value>{req_id}</value>
          </entry>
          <entry>
             <key>CustomerCIF</key>
             <value>{slot_user_cif}</value>
          </entry>
          <entry>
             <key>EmiratesID</key>
             <value>{slot_NationId}</value>
          </entry>
          <entry>
             <key>CustomerName</key>
             <value>{slot_FullName}</value>
          </entry>
          <entry>
             <key>EmailID</key>
             <value>{slot_email}</value>
          </entry>
          <entry>
             <key>MobileNumber</key>
             <value>{slot_rmn_temp}</value>
          </entry>
          <entry>
             <key>Language</key>
             <value>EN</value>
          </entry>
          <entry>
             <key>FinnOneAPSID</key>
             <value>{slot_FinnOneAPSID}</value>
          </entry>
          <entry>
             <key>SourceChannel</key>
             <value>DPA</value>
          </entry>
          <entry>
             <key>XRefNo</key>
             <value>{slot_FinnOneAPSID}</value>
          </entry>
          <entry>
             <key>AffordFlag</key>
             <value>N</value>
          </entry>
          <entry>
             <key>Income</key>
             <value>{slot_salary}</value>
          </entry>
          <entry>
             <key>FamilyInUAE</key>
             <value></value>
          </entry>
          <entry>
             <key>MaritalStatus</key>
             <value></value>
          </entry>
          <entry>
             <key>Profile</key>
             <value></value>
          </entry>
          <entry>
             <key>NoOfDependents</key>
             <value>0</value>
          </entry>
          <entry>
             <key>NoOfChildren</key>
             <value>0</value>
          </entry>
          <entry>
             <key>NoOfchildAtSchool</key>
             <value>0</value>
          </entry>
          <entry>
             <key>Accommodation</key>
             <value></value>
          </entry>
          <entry>
             <key>AccomodationType</key>
             <value></value>
          </entry>
          <entry>
             <key>NoPropertiesOwnedUAE</key>
             <value>0</value>
          </entry>
          <entry>
             <key>NoDomesticWorkerEmployed</key>
             <value>0</value>
          </entry>
          <entry>
             <key>WagesPaidDomesticWorkers</key>
             <value>0</value>
          </entry>
          <entry>
             <key>MislFinancialObligation</key>
             <value>0</value>
          </entry>
          <entry>
             <key>MinThresholdMonthlyFoodExpenses</key>
             <value>{slot_min_FoodExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdHousingRentExpenses</key>
             <value>{slot_min_HousingRentExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdAverageEducationExpenses</key>
             <value>{slot_min_AverageEducationExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdAvgHealthcareExpenses</key>
             <value>{slot_min_AvgHealthcareExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdInsuranceTakafulExpenses</key>
             <value>{slot_min_InsuranceTakafulExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdTravelExpenses</key>
             <value>{slot_min_TravelExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdPropertyTaxes</key>
             <value>{slot_min_PropertyTaxes}</value>
          </entry>
          <entry>
             <key>MinThresholdUtilityInternetMobileCosts</key>
             <value>{slot_min_UtilityInternetMobileCosts}</value>
          </entry>
          <entry>
             <key>MinThresholdChildSpousalExpenses</key>
             <value>{slot_min_ChildSpousalExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdWagesPaidDomesticWorkers</key>
             <value>{slot_min_WagesPaidDomesticWorkers}</value>
          </entry>
          <entry>
             <key>MinThresholdCostMaintenanceServices</key>
             <value>{slot_min_CostMaintenanceServices}</value>
          </entry>
          <entry>
             <key>MinThresholdOthersExpectedExpenses</key>
             <value>{slot_min_OthersExpectedExpenses}</value>
          </entry>
          <entry>
             <key>MinThresholdMiscellaneousExpenses</key>
             <value>{slot_min_MiscellaneousExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdMonthlyFoodExpenses</key>
             <value>{slot_avg_FoodExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdHousingRentExpenses</key>
             <value>{slot_avg_HousingRentExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdAverageEducationExpenses</key>
             <value>{slot_avg_AverageEducationExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdAvgHealthcareExpenses</key>
             <value>{slot_avg_AvgHealthcareExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdInsuranceTakafulExpenses</key>
             <value>{slot_avg_InsuranceTakafulExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdTravelExpenses</key>
             <value>{slot_avg_TravelExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdPropertyTaxes</key>
             <value>{slot_avg_PropertyTaxes}</value>
          </entry>
          <entry>
             <key>AvgThresholdUtilityInternetMobileCosts</key>
             <value>{slot_avg_UtilityInternetMobileCosts}</value>
          </entry>
          <entry>
             <key>AvgThresholdChildSpousalExpenses</key>
             <value>{slot_avg_ChildSpousalExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdWagesPaidDomesticWorkers</key>
             <value>{slot_avg_WagesPaidDomesticWorkers}</value>
          </entry>
          <entry>
             <key>AvgThresholdCostMaintenanceServices</key>
             <value>{slot_avg_CostMaintenanceServices}</value>
          </entry>
          <entry>
             <key>AvgThresholdOthersExpectedExpenses</key>
             <value>{slot_avg_OthersExpectedExpenses}</value>
          </entry>
          <entry>
             <key>AvgThresholdMiscellaneousExpenses</key>
             <value>{slot_avg_MiscellaneousExpenses}</value>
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
             <value>{channel_id}</value>
          </entry>
          <entry>
             <key>TemplateType</key>
             <value>Affordability_Notification</value>
          </entry>
       </MessageRequestBody>
    </TransactionAlertRequest>
    """
    
    xml=xml_preprocess(affordability_service)
    xml.replace("slot_FullName",slot_FullName)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_affordability_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_get_offer_request)
